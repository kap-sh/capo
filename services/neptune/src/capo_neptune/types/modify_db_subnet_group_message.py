"""Generated from Smithy shape ``com.amazonaws.neptune#ModifyDBSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string
    import capo_neptune.types.subnet_identifier_list


class ModifyDBSubnetGroupMessage(TypedDict, closed=True):
    db_subnet_group_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name for the DB subnet group. This value is stored as a lowercase string. You can't modify the default subnet group.</p> <p>Constraints: Must match the name of an existing DBSubnetGroup. Must not be default.</p> <p>Example: <code>mySubnetgroup</code> </p>"""
    db_subnet_group_description: NotRequired["capo_neptune.types.string.String"]
    """<p>The description for the DB subnet group.</p>"""
    subnet_ids: NotRequired[
        "capo_neptune.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>The EC2 subnet IDs for the DB subnet group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBSubnetGroupMessage, pairs: list[tuple[str, str]], prefix: str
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
        import capo_neptune.types.subnet_identifier_list

        capo_neptune.types.subnet_identifier_list._serialize_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetIds"
        )
