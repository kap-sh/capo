"""Generated from Smithy shape ``com.amazonaws.docdb#CopyDBClusterParameterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb.types.string
    import capo_docdb.types.tag_list


class CopyDBClusterParameterGroupMessage(TypedDict, closed=True):
    source_db_cluster_parameter_group_identifier: NotRequired[
        "capo_docdb.types.string.String"
    ]
    """<p>The identifier or Amazon Resource Name (ARN) for the source cluster parameter group.</p> <p>Constraints:</p> <ul> <li> <p>Must specify a valid cluster parameter group.</p> </li> <li> <p>If the source cluster parameter group is in the same Amazon Web Services Region as the copy, specify a valid parameter group identifier; for example, <code>my-db-cluster-param-group</code>, or a valid ARN.</p> </li> <li> <p>If the source parameter group is in a different Amazon Web Services Region than the copy, specify a valid cluster parameter group ARN; for example, <code>arn:aws:rds:us-east-1:123456789012:sample-cluster:sample-parameter-group</code>.</p> </li> </ul>"""
    target_db_cluster_parameter_group_identifier: NotRequired[
        "capo_docdb.types.string.String"
    ]
    """<p>The identifier for the copied cluster parameter group.</p> <p>Constraints:</p> <ul> <li> <p>Cannot be null, empty, or blank.</p> </li> <li> <p>Must contain from 1 to 255 letters, numbers, or hyphens. </p> </li> <li> <p>The first character must be a letter.</p> </li> <li> <p>Cannot end with a hyphen or contain two consecutive hyphens. </p> </li> </ul> <p>Example: <code>my-cluster-param-group1</code> </p>"""
    target_db_cluster_parameter_group_description: NotRequired[
        "capo_docdb.types.string.String"
    ]
    """<p>A description for the copied cluster parameter group.</p>"""
    tags: NotRequired["capo_docdb.types.tag_list.TagList"]
    """<p>The tags that are to be assigned to the parameter group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CopyDBClusterParameterGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_db_cluster_parameter_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}SourceDBClusterParameterGroupIdentifier",
                str(value["source_db_cluster_parameter_group_identifier"]),
            )
        )
    if "target_db_cluster_parameter_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}TargetDBClusterParameterGroupIdentifier",
                str(value["target_db_cluster_parameter_group_identifier"]),
            )
        )
    if "target_db_cluster_parameter_group_description" in value:
        pairs.append(
            (
                f"{key_prefix}TargetDBClusterParameterGroupDescription",
                str(value["target_db_cluster_parameter_group_description"]),
            )
        )
    if "tags" in value:
        import capo_docdb.types.tag_list

        capo_docdb.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
