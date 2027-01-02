"""Generated from Smithy shape ``com.amazonaws.fis#ActionTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.target_resource_type_id


class ActionTarget(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_fis.types.target_resource_type_id.TargetResourceTypeId"
    ]
    """<p>The resource type of the target.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionTarget:
    out: ActionTarget = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    return out
