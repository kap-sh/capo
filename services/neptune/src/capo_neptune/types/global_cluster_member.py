"""Generated from Smithy shape ``com.amazonaws.neptune#GlobalClusterMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.boolean
    import capo_neptune.types.readers_arn_list
    import capo_neptune.types.string


class GlobalClusterMember(TypedDict, closed=True):
    db_cluster_arn: NotRequired["capo_neptune.types.string.String"]
    """<p> The Amazon Resource Name (ARN) for each Neptune cluster. </p>"""
    readers: NotRequired["capo_neptune.types.readers_arn_list.ReadersArnList"]
    """<p> The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the Neptune global database. </p>"""
    is_writer: NotRequired["capo_neptune.types.boolean.Boolean"]
    """<p> Specifies whether the Neptune cluster is the primary cluster (that is, has read-write capability) for the Neptune global database with which it is associated. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalClusterMember:
    out: GlobalClusterMember = {}  # type: ignore[typeddict-item]
    child_db_cluster_arn = el.find("DBClusterArn")
    if child_db_cluster_arn is not None:
        out["db_cluster_arn"] = str(child_db_cluster_arn.text or "")
    child_readers = el.find("Readers")
    if child_readers is not None:
        import capo_neptune.types.readers_arn_list

        out["readers"] = capo_neptune.types.readers_arn_list._deserialize_query(
            child_readers
        )
    child_is_writer = el.find("IsWriter")
    if child_is_writer is not None:
        out["is_writer"] = (child_is_writer.text or "").lower() == "true"
    return out
