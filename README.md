# Applied Delta Lake to Medallion Architecture Presentation

This project is set up to create a reveal.js presentation where each slide is a separate markdown file.

## How to use

1.  **Add Slides**: Create new `.md` files in the `slides/` directory.
    -   Files are sorted alphabetically, so prefix them with numbers (e.g., `01-intro.md`, `02-details.md`).
    -   Each file represents one horizontal slide by default.
    -   You can use `---` on a single line within a file to create a new horizontal slide in the same file.
    -   You can use `--` on a single line within a file to create a vertical slide.

2.  **Run Development Server**:
    ```bash
    pnpm dev
    ```
    This will start a local server (usually at http://localhost:5173).

3.  **Build for Production**:
    ```bash
    pnpm build
    ```

## Project Structure

- `slides/`: Put your markdown slides here.
- `src/index.js`: The loader that automatically finds and injects slides.
- `index.html`: The main entry point.
- `package.json`: Project configuration and dependencies.
