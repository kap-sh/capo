"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class DBClusterGroupMember(TypedDict, closed=True):
    db_cluster_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the DB cluster.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupMember:
    out: DBClusterGroupMember = {}  # type: ignore[typeddict-item]
    child_db_cluster_arn = el.find("DBClusterArn")
    if child_db_cluster_arn is not None:
        out["db_cluster_arn"] = str(child_db_cluster_arn.text or "")
    return out
