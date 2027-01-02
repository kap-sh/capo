"""Generated from Smithy shape ``com.amazonaws.textract#AnalyzeExpenseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.document


class AnalyzeExpenseRequest(TypedDict, closed=True):
    document: "capo_textract.types.document.Document"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AnalyzeExpenseRequest) -> dict:
    out: dict = {}
    import capo_textract.types.document

    out["Document"] = capo_textract.types.document._serialize_aws_json_1_1(
        value["document"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnalyzeExpenseRequest) -> dict:
    out: dict = {}
    import capo_textract.types.document

    out["Document"] = capo_textract.types.document._serialize_cbor(value["document"])
    return out
