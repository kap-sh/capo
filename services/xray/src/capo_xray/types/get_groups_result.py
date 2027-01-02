"""Generated from Smithy shape ``com.amazonaws.xray#GetGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.group_summary_list
    import capo_xray.types.string


class GetGroupsResult(TypedDict, closed=True):
    groups: NotRequired["capo_xray.types.group_summary_list.GroupSummaryList"]
    """<p>The collection of all active groups.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGroupsResult:
    out: GetGroupsResult = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_xray.types.group_summary_list

        out["groups"] = capo_xray.types.group_summary_list._deserialize_json(
            data["Groups"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
