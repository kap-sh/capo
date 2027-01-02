"""Generated from Smithy shape ``com.amazonaws.docdb#CreateDBSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb.types.string
    import capo_docdb.types.subnet_identifier_list
    import capo_docdb.types.tag_list


class CreateDBSubnetGroupMessage(TypedDict, closed=True):
    db_subnet_group_name: NotRequired["capo_docdb.types.string.String"]
    """<p>The name for the subnet group. This value is stored as a lowercase string.</p> <p>Constraints: Must contain no more than 255 letters, numbers, periods, underscores, spaces, or hyphens. Must not be default.</p> <p>Example: <code>mySubnetgroup</code> </p>"""
    db_subnet_group_description: NotRequired["capo_docdb.types.string.String"]
    """<p>The description for the subnet group.</p>"""
    subnet_ids: NotRequired[
        "capo_docdb.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>The Amazon EC2 subnet IDs for the subnet group.</p>"""
    tags: NotRequired["capo_docdb.types.tag_list.TagList"]
    """<p>The tags to be assigned to the subnet group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateDBSubnetGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_subnet_group_name" in value:
        pairs.append(
            (f"{key_prefix}DBSubnetGroupName", str(value["db_subnet_group_name"]))
        )
    if "db_subnet_group_description" in value:
        pairs.append(
            (
                f"{key_prefix}DBSubnetGroupDescription",
                str(value["db_subnet_group_description"]),
            )
        )
    if "subnet_ids" in value:
        import capo_docdb.types.subnet_identifier_list

        capo_docdb.types.subnet_identifier_list._serialize_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetIds"
        )
    if "tags" in value:
        import capo_docdb.types.tag_list

        capo_docdb.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
