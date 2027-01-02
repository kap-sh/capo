"""Generated from Smithy shape ``com.amazonaws.workdocs#DescribeGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.group_metadata_list
    import capo_workdocs.types.marker_type


class DescribeGroupsResponse(TypedDict, closed=True):
    groups: NotRequired["capo_workdocs.types.group_metadata_list.GroupMetadataList"]
    """<p>The list of groups.</p>"""
    marker: NotRequired["capo_workdocs.types.marker_type.MarkerType"]
    """<p>The marker to use when requesting the next set of results. If there are no additional results, the string is empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeGroupsResponse:
    out: DescribeGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_workdocs.types.group_metadata_list

        out["groups"] = capo_workdocs.types.group_metadata_list._deserialize_json(
            data["Groups"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
