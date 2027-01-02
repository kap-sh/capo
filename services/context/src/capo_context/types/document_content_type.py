"""Generated from Smithy shape ``com.amazonaws.context#DocumentContentType``."""

from typing import Literal, TypeAlias, cast

"""<p>A document's content type, as you declare it. <code>YAML</code> covers <code>.yaml</code> and <code>.yml</code> files.</p>"""
DocumentContentType: TypeAlias = Literal[
    "CSV",
    "JSON",
    "YAML",
    "MARKDOWN",
    "SQL",
    "TXT",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DocumentContentType) -> str:
    return value


def _deserialize_cbor(data: str) -> DocumentContentType:
    return cast(DocumentContentType, data)
