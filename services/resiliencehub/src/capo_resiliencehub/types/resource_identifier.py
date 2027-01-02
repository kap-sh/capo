"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ResourceIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.logical_resource_id
    import capo_resiliencehub.types.string255


class ResourceIdentifier(TypedDict, closed=True):
    logical_resource_id: NotRequired[
        "capo_resiliencehub.types.logical_resource_id.LogicalResourceId"
    ]
    """<p>Logical identifier of the drifted resource.</p>"""
    resource_type: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Type of the drifted resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceIdentifier:
    out: ResourceIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("logicalResourceId") is not None:
        import capo_resiliencehub.types.logical_resource_id

        out["logical_resource_id"] = (
            capo_resiliencehub.types.logical_resource_id._deserialize_json(
                data["logicalResourceId"]
            )
        )
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    return out
