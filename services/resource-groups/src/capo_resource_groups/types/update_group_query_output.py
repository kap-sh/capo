"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UpdateGroupQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_query


class UpdateGroupQueryOutput(TypedDict, closed=True):
    group_query: NotRequired["capo_resource_groups.types.group_query.GroupQuery"]
    """<p>The updated resource query associated with the resource group after the update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGroupQueryOutput:
    out: UpdateGroupQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("GroupQuery") is not None:
        import capo_resource_groups.types.group_query

        out["group_query"] = capo_resource_groups.types.group_query._deserialize_json(
            data["GroupQuery"]
        )
    return out
