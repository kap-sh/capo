"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ResourceSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.resource_type


class ResourceSpecification(TypedDict, closed=True):
    reserved_bitrate: NotRequired["int"]
    """<p> The amount of outbound bandwidth that is discounted in the offering.</p>"""
    resource_type: NotRequired["capo_mediaconnect.types.resource_type.ResourceType"]
    """<p> The type of resource and the unit that is being billed for.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceSpecification:
    out: ResourceSpecification = {}  # type: ignore[typeddict-item]
    if data.get("reservedBitrate") is not None:
        out["reserved_bitrate"] = data["reservedBitrate"]
    if data.get("resourceType") is not None:
        import capo_mediaconnect.types.resource_type

        out["resource_type"] = capo_mediaconnect.types.resource_type._deserialize_json(
            data["resourceType"]
        )
    return out
