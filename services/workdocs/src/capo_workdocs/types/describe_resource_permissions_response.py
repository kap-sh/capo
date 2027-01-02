"""Generated from Smithy shape ``com.amazonaws.workdocs#DescribeResourcePermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.page_marker_type
    import capo_workdocs.types.principal_list


class DescribeResourcePermissionsResponse(TypedDict, closed=True):
    principals: NotRequired["capo_workdocs.types.principal_list.PrincipalList"]
    """<p>The principals.</p>"""
    marker: NotRequired["capo_workdocs.types.page_marker_type.PageMarkerType"]
    """<p>The marker to use when requesting the next set of results. If there are no additional results, the string is empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeResourcePermissionsResponse:
    out: DescribeResourcePermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Principals") is not None:
        import capo_workdocs.types.principal_list

        out["principals"] = capo_workdocs.types.principal_list._deserialize_json(
            data["Principals"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
