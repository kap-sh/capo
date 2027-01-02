"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocumentContentType``."""

from typing import Literal, TypeAlias, cast

"""<p>A document's content type, as you declare it. Valid values:</p> <ul> <li> <p> <code>PDF</code> - A PDF document.</p> </li> <li> <p> <code>TXT</code> - Plain text.</p> </li> <li> <p> <code>MARKDOWN</code> - Markdown. A connection's <code>fileType</code> filter calls this type <code>MD</code>.</p> </li> <li> <p> <code>CSV</code> - Comma-separated values.</p> </li> <li> <p> <code>JSON</code> - A JSON document.</p> </li> <li> <p> <code>YAML</code> - A YAML document.</p> </li> <li> <p> <code>DOC</code> - A Word 97-2003 document or template (.doc or .dot), with or without macros.</p> </li> <li> <p> <code>DOCX</code> - A Word document saved as .docx, without macros. A Word template (.dotx) and a Word document or template with macros enabled (.docm or .dotm) are refused as <code>DOCX</code>.</p> </li> <li> <p> <code>HTML</code> - An HTML document. Send an XHTML document as <code>HTML</code>.</p> </li> </ul> <p>There is no RTF type. Save an RTF document as DOCX or PDF first.</p>"""
OntologyInductionDocumentContentType: TypeAlias = Literal[
    "PDF",
    "TXT",
    "MARKDOWN",
    "CSV",
    "JSON",
    "YAML",
    "DOC",
    "DOCX",
    "HTML",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyInductionDocumentContentType) -> str:
    return value


def _deserialize_cbor(data: str) -> OntologyInductionDocumentContentType:
    return cast(OntologyInductionDocumentContentType, data)
