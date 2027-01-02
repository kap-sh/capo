"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ResourceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.resource_status_value


class ResourceStatus(TypedDict, closed=True):
    name: NotRequired[
        "capo_resource_groups.types.resource_status_value.ResourceStatusValue"
    ]
    """<p>The current status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceStatus:
    out: ResourceStatus = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_resource_groups.types.resource_status_value

        out["name"] = (
            capo_resource_groups.types.resource_status_value._deserialize_json(
                data["Name"]
            )
        )
    return out
