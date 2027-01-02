"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterOptionGroupStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class DBClusterOptionGroupStatus(TypedDict, closed=True):
    db_cluster_option_group_name: NotRequired["capo_rds.types.string.String"]
    """<p>Specifies the name of the DB cluster option group.</p>"""
    status: NotRequired["capo_rds.types.string.String"]
    """<p>Specifies the status of the DB cluster option group.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterOptionGroupStatus:
    out: DBClusterOptionGroupStatus = {}  # type: ignore[typeddict-item]
    child_db_cluster_option_group_name = el.find("DBClusterOptionGroupName")
    if child_db_cluster_option_group_name is not None:
        out["db_cluster_option_group_name"] = str(
            child_db_cluster_option_group_name.text or ""
        )
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    return out
