"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyClusterDbRevisionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class ModifyClusterDbRevisionMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The unique identifier of a cluster whose database revision you want to modify. </p> <p>Example: <code>examplecluster</code> </p>"""
    revision_target: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the database revision. You can retrieve this value from the response to the <a>DescribeClusterDbRevisions</a> request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyClusterDbRevisionMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "revision_target" in value:
        pairs.append((f"{key_prefix}RevisionTarget", str(value["revision_target"])))
