"""Generated from Smithy shape ``com.amazonaws.neptune#RemoveFromGlobalClusterMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.global_cluster_identifier
    import capo_neptune.types.string


class RemoveFromGlobalClusterMessage(TypedDict, closed=True):
    global_cluster_identifier: NotRequired[
        "capo_neptune.types.global_cluster_identifier.GlobalClusterIdentifier"
    ]
    """<p>The identifier of the Neptune global database from which to detach the specified Neptune DB cluster.</p>"""
    db_cluster_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The Amazon Resource Name (ARN) identifying the cluster to be detached from the Neptune global database cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveFromGlobalClusterMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "global_cluster_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}GlobalClusterIdentifier",
                str(value["global_cluster_identifier"]),
            )
        )
    if "db_cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}DbClusterIdentifier", str(value["db_cluster_identifier"]))
        )
