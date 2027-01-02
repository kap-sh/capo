"""Generated from Smithy shape ``com.amazonaws.rds#CopyDBParameterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string
    import capo_rds.types.tag_list


class CopyDBParameterGroupMessage(TypedDict, closed=True):
    source_db_parameter_group_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier or ARN for the source DB parameter group. For information about creating an ARN, see <a href="https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing"> Constructing an ARN for Amazon RDS</a> in the <i>Amazon RDS User Guide</i>.</p> <p>Constraints:</p> <ul> <li> <p>Must specify a valid DB parameter group.</p> </li> </ul>"""
    target_db_parameter_group_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier for the copied DB parameter group.</p> <p>Constraints:</p> <ul> <li> <p>Can't be null, empty, or blank</p> </li> <li> <p>Must contain from 1 to 255 letters, numbers, or hyphens</p> </li> <li> <p>First character must be a letter</p> </li> <li> <p>Can't end with a hyphen or contain two consecutive hyphens</p> </li> </ul> <p>Example: <code>my-db-parameter-group</code> </p>"""
    target_db_parameter_group_description: NotRequired["capo_rds.types.string.String"]
    """<p>A description for the copied DB parameter group.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: CopyDBParameterGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_db_parameter_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}SourceDBParameterGroupIdentifier",
                str(value["source_db_parameter_group_identifier"]),
            )
        )
    if "target_db_parameter_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}TargetDBParameterGroupIdentifier",
                str(value["target_db_parameter_group_identifier"]),
            )
        )
    if "target_db_parameter_group_description" in value:
        pairs.append(
            (
                f"{key_prefix}TargetDBParameterGroupDescription",
                str(value["target_db_parameter_group_description"]),
            )
        )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
