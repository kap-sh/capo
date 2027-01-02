"""Generated from Smithy shape ``com.amazonaws.textract#Prediction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.non_empty_string
    import capo_textract.types.percent


class Prediction(TypedDict, closed=True):
    value: NotRequired["capo_textract.types.non_empty_string.NonEmptyString"]
    """<p>The predicted value of a detected object.</p>"""
    confidence: NotRequired["capo_textract.types.percent.Percent"]
    """<p>Amazon Textract's confidence in its predicted value.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Prediction:
    out: Prediction = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Prediction:
    out: Prediction = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
