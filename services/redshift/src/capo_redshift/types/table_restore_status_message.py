"""Generated from Smithy shape ``com.amazonaws.redshift#TableRestoreStatusMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.table_restore_status_list


class TableRestoreStatusMessage(TypedDict, closed=True):
    table_restore_status_details: NotRequired[
        "capo_redshift.types.table_restore_status_list.TableRestoreStatusList"
    ]
    """<p>A list of status details for one or more table restore requests.</p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>A pagination token that can be used in a subsequent <a>DescribeTableRestoreStatus</a> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TableRestoreStatusMessage:
    out: TableRestoreStatusMessage = {}  # type: ignore[typeddict-item]
    child_table_restore_status_details = el.find("TableRestoreStatusDetails")
    if child_table_restore_status_details is not None:
        import capo_redshift.types.table_restore_status_list

        out["table_restore_status_details"] = (
            capo_redshift.types.table_restore_status_list._deserialize_query(
                child_table_restore_status_details
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
