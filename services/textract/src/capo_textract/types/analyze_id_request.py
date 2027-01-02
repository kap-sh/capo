"""Generated from Smithy shape ``com.amazonaws.textract#AnalyzeIDRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.document_pages


class AnalyzeIDRequest(TypedDict, closed=True):
    document_pages: "capo_textract.types.document_pages.DocumentPages"
    """<p>The document being passed to AnalyzeID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AnalyzeIDRequest) -> dict:
    out: dict = {}
    import capo_textract.types.document_pages

    out["DocumentPages"] = capo_textract.types.document_pages._serialize_aws_json_1_1(
        value["document_pages"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnalyzeIDRequest) -> dict:
    out: dict = {}
    import capo_textract.types.document_pages

    out["DocumentPages"] = capo_textract.types.document_pages._serialize_cbor(
        value["document_pages"]
    )
    return out
