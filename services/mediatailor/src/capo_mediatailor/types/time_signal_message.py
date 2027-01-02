"""Generated from Smithy shape ``com.amazonaws.mediatailor#TimeSignalMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.segmentation_descriptor_list


class TimeSignalMessage(TypedDict, closed=True):
    segmentation_descriptors: NotRequired[
        "capo_mediatailor.types.segmentation_descriptor_list.SegmentationDescriptorList"
    ]
    """<p>The configurations for the SCTE-35 <code>segmentation_descriptor</code> message(s) sent with the <code>time_signal</code> message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeSignalMessage) -> dict:
    out: dict = {}
    if "segmentation_descriptors" in value:
        import capo_mediatailor.types.segmentation_descriptor_list

        out["SegmentationDescriptors"] = (
            capo_mediatailor.types.segmentation_descriptor_list._serialize_json(
                value["segmentation_descriptors"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TimeSignalMessage:
    out: TimeSignalMessage = {}  # type: ignore[typeddict-item]
    if data.get("SegmentationDescriptors") is not None:
        import capo_mediatailor.types.segmentation_descriptor_list

        out["segmentation_descriptors"] = (
            capo_mediatailor.types.segmentation_descriptor_list._deserialize_json(
                data["SegmentationDescriptors"]
            )
        )
    return out
