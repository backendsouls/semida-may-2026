.PHONY: build-base build up stop clean help

# Default target
help:
	@echo "Medallion Pipeline Management:"
	@echo "  make build-base   - Build the shared dependency image (Required first time)"
	@echo "  make build        - Build all service images"
	@echo "  make up           - Start the entire pipeline"
	@echo "  make stop         - Stop services and remove containers"
	@echo "  make clean        - Stop services and wipe ALL generated data/images"

build-base:
	docker compose build base-image

build: build-base
	docker compose build

up:
	docker compose up

stop:
	docker compose down --remove-orphans -v

clean:
	docker compose down -v --rmi local --remove-orphans
	@echo "Wiping generated data..."
	rm -rf .data/bronze .data/silver .data/gold .data/handoff .data/api_audit.db
	@echo "Cleanup complete."
