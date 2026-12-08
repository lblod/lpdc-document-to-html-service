import time
from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.document_converter import DocumentConverter as DoclingDocumentConverter

from converters.document_converter import DocumentConverter


class DoclingWordConverter(DocumentConverter):
    def __init__(self) -> None:
        self._converter = DoclingDocumentConverter(
            allowed_formats=[
                InputFormat.DOCX,
                InputFormat.ODT,
            ],
        )

    def convert_to_html(self, source_path: Path) -> str:
        source_path = Path(source_path)

        if not source_path.is_file():
            raise FileNotFoundError(
                f"Word processing file does not exist: {source_path}"
            )

        if source_path.suffix.lower() not in (".docx", ".odt"):
            raise ValueError(
                f"Unsupported word processing format: {source_path}"
            )

        start = time.perf_counter()
        result = self._converter.convert(source=source_path)
        convert_seconds = time.perf_counter() - start

        if result.document is None:
            raise RuntimeError(
                f"Docling produced no document for: {source_path}"
            )

        start = time.perf_counter()
        html = result.document.export_to_html()
        export_seconds = time.perf_counter() - start

        print(
            f"Docling conversion of {source_path.name}: "
            f"convert={convert_seconds:.2f}s, "
            f"html export={export_seconds:.2f}s, "
            f"total={convert_seconds + export_seconds:.2f}s",
            flush=True,
        )

        return html
