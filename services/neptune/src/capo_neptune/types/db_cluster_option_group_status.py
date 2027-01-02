"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterOptionGroupStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string


class DBClusterOptionGroupStatus(TypedDict, closed=True):
    db_cluster_option_group_name: NotRequired["capo_neptune.types.string.String"]
    """<p>Not supported by Neptune.</p>"""
    status: NotRequired["capo_neptune.types.string.String"]
    """<p>Not supported by Neptune.</p>"""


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
