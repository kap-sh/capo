"""Generated from Smithy shape ``com.amazonaws.textract#ExpenseType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.percent
    import capo_textract.types.string


class ExpenseType(TypedDict, closed=True):
    text: NotRequired["capo_textract.types.string.String"]
    """<p>The word or line of text detected by Amazon Textract.</p>"""
    confidence: NotRequired["capo_textract.types.percent.Percent"]
    """<p>The confidence of accuracy, as a percentage.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExpenseType:
    out: ExpenseType = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ExpenseType:
    out: ExpenseType = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
