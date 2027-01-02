"""Generated from Smithy shape ``com.amazonaws.comprehend#SentimentScore``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.float


class SentimentScore(TypedDict, closed=True):
    positive: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The level of confidence that Amazon Comprehend has in the accuracy of its detection of the <code>POSITIVE</code> sentiment.</p>"""
    negative: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The level of confidence that Amazon Comprehend has in the accuracy of its detection of the <code>NEGATIVE</code> sentiment.</p>"""
    neutral: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The level of confidence that Amazon Comprehend has in the accuracy of its detection of the <code>NEUTRAL</code> sentiment.</p>"""
    mixed: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The level of confidence that Amazon Comprehend has in the accuracy of its detection of the <code>MIXED</code> sentiment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SentimentScore:
    out: SentimentScore = {}  # type: ignore[typeddict-item]
    if data.get("Positive") is not None:
        out["positive"] = float(data["Positive"])
    if data.get("Negative") is not None:
        out["negative"] = float(data["Negative"])
    if data.get("Neutral") is not None:
        out["neutral"] = float(data["Neutral"])
    if data.get("Mixed") is not None:
        out["mixed"] = float(data["Mixed"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SentimentScore:
    out: SentimentScore = {}  # type: ignore[typeddict-item]
    if data.get("Positive") is not None:
        out["positive"] = float(data["Positive"])
    if data.get("Negative") is not None:
        out["negative"] = float(data["Negative"])
    if data.get("Neutral") is not None:
        out["neutral"] = float(data["Neutral"])
    if data.get("Mixed") is not None:
        out["mixed"] = float(data["Mixed"])
    return out
