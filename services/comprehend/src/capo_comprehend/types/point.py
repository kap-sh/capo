"""Generated from Smithy shape ``com.amazonaws.comprehend#Point``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.float


class Point(TypedDict, closed=True):
    x: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The value of the X coordinate for a point on a polygon</p>"""
    y: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The value of the Y coordinate for a point on a polygon</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Point:
    out: Point = {}  # type: ignore[typeddict-item]
    if data.get("X") is not None:
        out["x"] = float(data["X"])
    if data.get("Y") is not None:
        out["y"] = float(data["Y"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Point:
    out: Point = {}  # type: ignore[typeddict-item]
    if data.get("X") is not None:
        out["x"] = float(data["X"])
    if data.get("Y") is not None:
        out["y"] = float(data["Y"])
    return out
