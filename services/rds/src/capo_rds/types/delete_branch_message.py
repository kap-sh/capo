"""Generated from Smithy shape ``com.amazonaws.rds#DeleteBranchMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rds.types.branch_source_identifier


class DeleteBranchMessage(TypedDict, closed=True):
    branch_name: "capo_rds.types.branch_source_identifier.BranchSourceIdentifier"
    """<p>The name or Amazon Resource Name (ARN) of the branch to delete. The branch must belong to the DB cluster that you specify in <code>DBClusterIdentifier</code>.</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.</p> </li> <li> <p>A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region.</p> </li> </ul>"""
    db_cluster_identifier: (
        "capo_rds.types.branch_source_identifier.BranchSourceIdentifier"
    )
    """<p>The name of the root DB cluster of the branch.</p> <p>Constraints: Must match the name of an existing DB cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteBranchMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}BranchName", str(value["branch_name"])))
    pairs.append(
        (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
    )
