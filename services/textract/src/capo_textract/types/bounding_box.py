"""Generated from Smithy shape ``com.amazonaws.textract#BoundingBox``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.float


class BoundingBox(TypedDict, closed=True):
    width: "capo_textract.types.float.Float"
    """<p>The width of the bounding box as a ratio of the overall document page width.</p>"""
    height: "capo_textract.types.float.Float"
    """<p>The height of the bounding box as a ratio of the overall document page height.</p>"""
    left: "capo_textract.types.float.Float"
    """<p>The left coordinate of the bounding box as a ratio of overall document page width.</p>"""
    top: "capo_textract.types.float.Float"
    """<p>The top coordinate of the bounding box as a ratio of overall document page height.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BoundingBox:
    out: BoundingBox = {}  # type: ignore[typeddict-item]
    if data.get("Width") is not None:
        out["width"] = float(data["Width"])
    else:
        out["width"] = 0
    if data.get("Height") is not None:
        out["height"] = float(data["Height"])
    else:
        out["height"] = 0
    if data.get("Left") is not None:
        out["left"] = float(data["Left"])
    else:
        out["left"] = 0
    if data.get("Top") is not None:
        out["top"] = float(data["Top"])
    else:
        out["top"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BoundingBox:
    out: BoundingBox = {}  # type: ignore[typeddict-item]
    if data.get("Width") is not None:
        out["width"] = float(data["Width"])
    else:
        out["width"] = 0
    if data.get("Height") is not None:
        out["height"] = float(data["Height"])
    else:
        out["height"] = 0
    if data.get("Left") is not None:
        out["left"] = float(data["Left"])
    else:
        out["left"] = 0
    if data.get("Top") is not None:
        out["top"] = float(data["Top"])
    else:
        out["top"] = 0
    return out
