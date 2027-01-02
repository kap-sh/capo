"""Generated from Smithy shape ``com.amazonaws.comprehend#BoundingBox``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.float


class BoundingBox(TypedDict, closed=True):
    height: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The height of the bounding box as a ratio of the overall document page height.</p>"""
    left: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The left coordinate of the bounding box as a ratio of overall document page width.</p>"""
    top: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The top coordinate of the bounding box as a ratio of overall document page height.</p>"""
    width: NotRequired["capo_comprehend.types.float.Float"]
    """<p>The width of the bounding box as a ratio of the overall document page width.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BoundingBox:
    out: BoundingBox = {}  # type: ignore[typeddict-item]
    if data.get("Height") is not None:
        out["height"] = float(data["Height"])
    if data.get("Left") is not None:
        out["left"] = float(data["Left"])
    if data.get("Top") is not None:
        out["top"] = float(data["Top"])
    if data.get("Width") is not None:
        out["width"] = float(data["Width"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BoundingBox:
    out: BoundingBox = {}  # type: ignore[typeddict-item]
    if data.get("Height") is not None:
        out["height"] = float(data["Height"])
    if data.get("Left") is not None:
        out["left"] = float(data["Left"])
    if data.get("Top") is not None:
        out["top"] = float(data["Top"])
    if data.get("Width") is not None:
        out["width"] = float(data["Width"])
    return out
