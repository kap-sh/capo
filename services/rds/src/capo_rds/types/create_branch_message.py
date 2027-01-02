"""Generated from Smithy shape ``com.amazonaws.rds#CreateBranchMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.branch_name
    import capo_rds.types.branch_scaling_configuration
    import capo_rds.types.branch_source_identifier
    import capo_rds.types.long_optional
    import capo_rds.types.tag_list


class CreateBranchMessage(TypedDict, closed=True):
    branch_name: "capo_rds.types.branch_name.BranchName"
    """<p>The name of the branch. The name must be unique among the branches of the root DB cluster.</p> <p>Branch names aren't case-sensitive. Amazon RDS keeps the name in the case that you specify, but a DB cluster can't have two branches whose names differ only in case.</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>Must contain from 1 to 63 alphanumeric characters or hyphens.</p> </li> <li> <p>First character must be a letter.</p> </li> </ul> <p>Example: <code>my-feature-branch</code> </p>"""
    scaling_configuration: NotRequired[
        "capo_rds.types.branch_scaling_configuration.BranchScalingConfiguration"
    ]
    """<p>The capacity settings of the branch.</p>"""
    source_branch_name: NotRequired[
        "capo_rds.types.branch_source_identifier.BranchSourceIdentifier"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the branch to create the branch from. The source branch must belong to the DB cluster that you specify in <code>SourceDBClusterIdentifier</code>.</p> <p>If you don't specify this parameter, Amazon RDS creates the branch from the DB cluster.</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.</p> </li> <li> <p>A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region.</p> </li> <li> <p>The source branch must be available.</p> </li> <li> <p>The source branch can't itself have been created from a branch.</p> </li> <li> <p>The source branch must expire in at least 3600 seconds (1 hour).</p> </li> <li> <p>Can't be specified with <code>TtlSeconds</code>.</p> </li> </ul>"""
    source_db_cluster_identifier: (
        "capo_rds.types.branch_source_identifier.BranchSourceIdentifier"
    )
    """<p>The identifier of the DB cluster to create the branch from. If you specify <code>SourceBranchName</code>, this is the root DB cluster of the source branch.</p> <p>You can specify either of the following:</p> <ul> <li> <p>The name of the DB cluster.</p> </li> <li> <p>The Amazon Resource Name (ARN) of the DB cluster.</p> </li> </ul> <p>You can't specify the DB cluster of a branch.</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>Must match the identifier of an existing DB cluster.</p> </li> <li> <p>The DB cluster and its writer DB instance must be available.</p> </li> <li> <p>A DB cluster ARN must be the ARN of a DB cluster in your Amazon Web Services account and Amazon Web Services Region.</p> </li> </ul>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>Tags to assign to the branch.</p>"""
    ttl_seconds: NotRequired["capo_rds.types.long_optional.LongOptional"]
    """<p>The number of seconds after the branch is created that Amazon RDS deletes it.</p> <p>Default: 86400 (24 hours)</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>Must be a value from 3600 (1 hour) to 7776000 (90 days).</p> </li> <li> <p>Can't be specified with <code>SourceBranchName</code>. A branch created from a branch expires when its source branch expires.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateBranchMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}BranchName", str(value["branch_name"])))
    if "scaling_configuration" in value:
        import capo_rds.types.branch_scaling_configuration

        capo_rds.types.branch_scaling_configuration._serialize_query(
            value["scaling_configuration"], pairs, f"{key_prefix}ScalingConfiguration"
        )
    if "source_branch_name" in value:
        pairs.append(
            (f"{key_prefix}SourceBranchName", str(value["source_branch_name"]))
        )
    pairs.append(
        (
            f"{key_prefix}SourceDBClusterIdentifier",
            str(value["source_db_cluster_identifier"]),
        )
    )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "ttl_seconds" in value:
        pairs.append((f"{key_prefix}TtlSeconds", str(value["ttl_seconds"])))
