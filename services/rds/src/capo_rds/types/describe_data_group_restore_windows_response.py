"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDataGroupRestoreWindowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_restore_window_list
    import capo_rds.types.marker


class DescribeDataGroupRestoreWindowsResponse(TypedDict, closed=True):
    data_group_restore_windows: NotRequired[
        "capo_rds.types.data_group_restore_window_list.DataGroupRestoreWindowList"
    ]
    """<p>A list of data group restore windows.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>A pagination token that can be used in a later <code>DescribeDataGroupRestoreWindows</code> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDataGroupRestoreWindowsResponse:
    out: DescribeDataGroupRestoreWindowsResponse = {}  # type: ignore[typeddict-item]
    child_data_group_restore_windows = el.find("DataGroupRestoreWindows")
    if child_data_group_restore_windows is not None:
        import capo_rds.types.data_group_restore_window_list

        out["data_group_restore_windows"] = (
            capo_rds.types.data_group_restore_window_list._deserialize_query(
                child_data_group_restore_windows
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
