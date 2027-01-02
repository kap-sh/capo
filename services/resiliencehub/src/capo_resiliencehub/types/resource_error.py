"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ResourceError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.error_message
    import capo_resiliencehub.types.string255


class ResourceError(TypedDict, closed=True):
    logical_resource_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Identifier of the logical resource. </p>"""
    physical_resource_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Identifier of the physical resource. </p>"""
    reason: NotRequired["capo_resiliencehub.types.error_message.ErrorMessage"]
    """<p> This is the error message. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceError:
    out: ResourceError = {}  # type: ignore[typeddict-item]
    if data.get("logicalResourceId") is not None:
        out["logical_resource_id"] = data["logicalResourceId"]
    if data.get("physicalResourceId") is not None:
        out["physical_resource_id"] = data["physicalResourceId"]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
