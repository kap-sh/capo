"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CreateReplicationSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.subnet_identifier_list
    import capo_database_migration_service.types.tag_list


class CreateReplicationSubnetGroupMessage(TypedDict, closed=True):
    replication_subnet_group_identifier: (
        "capo_database_migration_service.types.string.String"
    )
    """<p>The name for the replication subnet group. This value is stored as a lowercase string.</p> <p>Constraints: Must contain no more than 255 alphanumeric characters, periods, underscores, or hyphens. Must not be "default".</p> <p>Example: <code>mySubnetgroup</code> </p>"""
    replication_subnet_group_description: (
        "capo_database_migration_service.types.string.String"
    )
    """<p>The description for the subnet group. </p> <p>Constraints: This parameter Must not contain non-printable control characters.</p>"""
    subnet_ids: "capo_database_migration_service.types.subnet_identifier_list.SubnetIdentifierList"
    """<p>Two or more subnet IDs to be assigned to the subnet group.</p>"""
    tags: NotRequired["capo_database_migration_service.types.tag_list.TagList"]
    """<p>One or more tags to be assigned to the subnet group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateReplicationSubnetGroupMessage) -> dict:
    out: dict = {}
    out["ReplicationSubnetGroupIdentifier"] = value[
        "replication_subnet_group_identifier"
    ]
    out["ReplicationSubnetGroupDescription"] = value[
        "replication_subnet_group_description"
    ]
    import capo_database_migration_service.types.subnet_identifier_list

    out["SubnetIds"] = (
        capo_database_migration_service.types.subnet_identifier_list._serialize_aws_json_1_1(
            value["subnet_ids"]
        )
    )
    if "tags" in value:
        import capo_database_migration_service.types.tag_list

        out["Tags"] = (
            capo_database_migration_service.types.tag_list._serialize_aws_json_1_1(
                value["tags"]
            )
        )
    return out
