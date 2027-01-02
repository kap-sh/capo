"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GetGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group


class GetGroupOutput(TypedDict, closed=True):
    group: NotRequired["capo_resource_groups.types.group.Group"]
    """<p>A structure that contains the metadata details for the specified resource group. Use <a>GetGroupQuery</a> and <a>GetGroupConfiguration</a> to get those additional details of the resource group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGroupOutput:
    out: GetGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_resource_groups.types.group

        out["group"] = capo_resource_groups.types.group._deserialize_json(data["Group"])
    return out
