"""Run the notebook with an in-process IPython shell and save tables and figures."""
from pathlib import Path

import matplotlib
import nbformat
from IPython.core.interactiveshell import InteractiveShell
from IPython.utils.capture import capture_output


def main():
    path = Path("banking_review.ipynb")
    book = nbformat.read(path, as_version=4)
    matplotlib.use("module://matplotlib_inline.backend_inline")
    shell = InteractiveShell.instance()
    cells = (cell for cell in book.cells if cell.cell_type == "code")
    for number, cell in enumerate(cells, start=1):
        with capture_output() as captured:
            result = shell.run_cell(cell.source)
        result.raise_error()
        cell.execution_count = number
        cell.outputs = []
        if captured.stdout:
            cell.outputs.append(nbformat.v4.new_output("stream", name="stdout", text=captured.stdout))
        for item in captured.outputs:
            cell.outputs.append(nbformat.v4.new_output("display_data", data=item.data, metadata=item.metadata))
    nbformat.validate(book)
    nbformat.write(book, path)


if __name__ == "__main__":
    main()
