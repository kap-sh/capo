"""Generated from Smithy shape ``com.amazonaws.rekognition#AgeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.u_integer


class AgeRange(TypedDict, closed=True):
    low: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>The lowest estimated age.</p>"""
    high: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>The highest estimated age.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AgeRange:
    out: AgeRange = {}  # type: ignore[typeddict-item]
    if data.get("Low") is not None:
        out["low"] = data["Low"]
    if data.get("High") is not None:
        out["high"] = data["High"]
    return out
