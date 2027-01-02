"""Generated from Smithy shape ``com.amazonaws.mediatailor#ProgramStartEndMarkers``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.segmentation_upid_type_value


class ProgramStartEndMarkers(TypedDict, closed=True):
    segmentation_upid_type: (
        "capo_mediatailor.types.segmentation_upid_type_value.SegmentationUpidTypeValue"
    )
    """<p>An integer from 0 to 17 that identifies the format of the Unique Program Identifier (UPID), as defined in Table 20 of the SCTE-35 specification. If you specify 0 (not used), <code>SegmentationUpid</code> must be an empty string.</p>"""
    segmentation_upid: "capo_mediatailor.types.__string.__string"
    """<p>The Unique Program Identifier (UPID) value in the SCTE-35 segmentation descriptor. The format depends on <code>SegmentationUpidType</code>. The value can be up to 255 bytes and can contain only printable ASCII characters. If <code>SegmentationUpidType</code> is 0, specify an empty string.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProgramStartEndMarkers) -> dict:
    out: dict = {}
    out["SegmentationUpidType"] = value["segmentation_upid_type"]
    out["SegmentationUpid"] = value["segmentation_upid"]
    return out


def _deserialize_json(data: dict) -> ProgramStartEndMarkers:
    out: ProgramStartEndMarkers = {}  # type: ignore[typeddict-item]
    if data.get("SegmentationUpidType") is not None:
        out["segmentation_upid_type"] = data["SegmentationUpidType"]
    else:
        out["segmentation_upid_type"] = 0
    if data.get("SegmentationUpid") is not None:
        out["segmentation_upid"] = data["SegmentationUpid"]
    else:
        out["segmentation_upid"] = ""
    return out
