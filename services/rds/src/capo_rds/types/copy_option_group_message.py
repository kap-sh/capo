"""Generated from Smithy shape ``com.amazonaws.rds#CopyOptionGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string
    import capo_rds.types.tag_list


class CopyOptionGroupMessage(TypedDict, closed=True):
    source_option_group_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier for the source option group.</p> <p>Constraints:</p> <ul> <li> <p>Must specify a valid option group.</p> </li> </ul>"""
    target_option_group_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier for the copied option group.</p> <p>Constraints:</p> <ul> <li> <p>Can't be null, empty, or blank</p> </li> <li> <p>Must contain from 1 to 255 letters, numbers, or hyphens</p> </li> <li> <p>First character must be a letter</p> </li> <li> <p>Can't end with a hyphen or contain two consecutive hyphens</p> </li> </ul> <p>Example: <code>my-option-group</code> </p>"""
    target_option_group_description: NotRequired["capo_rds.types.string.String"]
    """<p>The description for the copied option group.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: CopyOptionGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_option_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}SourceOptionGroupIdentifier",
                str(value["source_option_group_identifier"]),
            )
        )
    if "target_option_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}TargetOptionGroupIdentifier",
                str(value["target_option_group_identifier"]),
            )
        )
    if "target_option_group_description" in value:
        pairs.append(
            (
                f"{key_prefix}TargetOptionGroupDescription",
                str(value["target_option_group_description"]),
            )
        )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
