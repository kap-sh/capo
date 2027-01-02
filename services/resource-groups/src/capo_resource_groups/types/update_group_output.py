"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UpdateGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group


class UpdateGroupOutput(TypedDict, closed=True):
    group: NotRequired["capo_resource_groups.types.group.Group"]
    """<p>The update description of the resource group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGroupOutput:
    out: UpdateGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_resource_groups.types.group

        out["group"] = capo_resource_groups.types.group._deserialize_json(data["Group"])
    return out
