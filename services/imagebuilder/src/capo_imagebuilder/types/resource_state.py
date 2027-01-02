"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ResourceState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.resource_status


class ResourceState(TypedDict, closed=True):
    status: NotRequired["capo_imagebuilder.types.resource_status.ResourceStatus"]
    """<p>The status to which you want to move the image resource. Set the status to <code>AVAILABLE</code> to restore an image that's currently deprecated or disabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceState) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_imagebuilder.types.resource_status

        out["status"] = capo_imagebuilder.types.resource_status._serialize_json(
            value["status"]
        )
    return out
