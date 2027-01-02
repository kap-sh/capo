"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#MappedResourceConfigurationListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.type


class MappedResourceConfigurationListItem(TypedDict, closed=True):
    type: NotRequired["capo_kinesis_video.types.type.Type"]
    """<p>The type of the associated resource for the kinesis video stream.</p>"""
    arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the Kinesis Video Stream resource, associated with the stream.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MappedResourceConfigurationListItem:
    out: MappedResourceConfigurationListItem = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out
