import os
import glob
from abc import ABC, abstractmethod
from typing import List, Any
import duckdb
from deltalake import DeltaTable
from deltalake.writer import write_deltalake

# --- Configuration Helpers ---

def get_base_dir(file_path: str) -> str:
    """Calculates the absolute project root directory."""
    return os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(file_path)))))

from pydantic import BaseModel

# --- Domain Models ---

class TriggerMessage(BaseModel):
    source_path: str

class ActionResult:
    def __init__(self, count: int, message: str, sample: List[dict], summary: dict = None):
        self.count = count
        self.message = message
        self.sample = sample
        self.summary = summary or {}

# --- Interfaces (Abstractions) ---

class DataReader(ABC):
    @abstractmethod
    def read(self, path: str) -> Any:
        pass

class DataWriter(ABC):
    @abstractmethod
    def write(self, data: Any) -> str:
        pass

# --- Infrastructure (Concretions) ---

class FileSystemJsonReader(DataReader):
    def __init__(self, default_dir: str):
        self.default_dir = default_dir

    def read(self, path: str) -> duckdb.DuckDBPyRelation:
        target_path = path
        if path == "manual":
            list_of_files = glob.glob(os.path.join(self.default_dir, "*.log"))
            if not list_of_files:
                raise FileNotFoundError(f"No source logs found in {self.default_dir}")
            target_path = max(list_of_files, key=os.path.getctime)
        
        target_path = os.path.abspath(target_path)
        # Use DuckDB to read JSON
        return duckdb.read_json(target_path)

class DeltaTableReader(DataReader):
    def __init__(self, default_dir: str):
        self.default_dir = default_dir

    def read(self, path: str) -> duckdb.DuckDBPyRelation:
        if path == "manual":
            if not os.path.exists(self.default_dir) or not os.listdir(self.default_dir):
                raise FileNotFoundError(f"No data found in {self.default_dir}")
            
            dt = DeltaTable(self.default_dir)
            # Use to_pyarrow_table() which is the correct method for DeltaTable
            return duckdb.from_arrow(dt.to_pyarrow_table())
        
        return duckdb.read_parquet(path)

class DeltaTableWriter(DataWriter):
    def __init__(self, output_dir: str, mode: str = "append", partition_by: List[str] = None):
        self.output_dir = output_dir
        self.mode = mode
        self.partition_by = partition_by

    def write(self, data: Any) -> str:
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Robust conversion to Arrow Table based on input type
        if hasattr(data, 'to_arrow_table'):
            # DuckDB Relations
            data = data.to_arrow_table()
        elif hasattr(data, 'to_pyarrow_table'):
            # DeltaTable objects
            data = data.to_pyarrow_table()
            
        write_deltalake(
            self.output_dir, 
            data, 
            mode=self.mode, 
            partition_by=self.partition_by
        )
        return os.path.abspath(self.output_dir)
