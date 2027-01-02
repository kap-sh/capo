"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationSubnetGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.string_list
    import capo_database_migration_service.types.subnet_list


class ReplicationSubnetGroup(TypedDict, closed=True):
    replication_subnet_group_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The identifier of the replication instance subnet group.</p>"""
    replication_subnet_group_description: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>A description for the replication subnet group.</p>"""
    vpc_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of the VPC.</p>"""
    subnet_group_status: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The status of the subnet group.</p>"""
    subnets: NotRequired["capo_database_migration_service.types.subnet_list.SubnetList"]
    """<p>The subnets that are in the subnet group.</p>"""
    supported_network_types: NotRequired[
        "capo_database_migration_service.types.string_list.StringList"
    ]
    """<p>The IP addressing protocol supported by the subnet group. This is used by a replication instance with values such as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported.</p>"""
    is_read_only: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether the replication subnet group is read-only. When set to <code>true</code>, this subnet group is managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only subnet groups through their associated zero-ETL integration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReplicationSubnetGroup:
    out: ReplicationSubnetGroup = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationSubnetGroupIdentifier") is not None:
        out["replication_subnet_group_identifier"] = data[
            "ReplicationSubnetGroupIdentifier"
        ]
    if data.get("ReplicationSubnetGroupDescription") is not None:
        out["replication_subnet_group_description"] = data[
            "ReplicationSubnetGroupDescription"
        ]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetGroupStatus") is not None:
        out["subnet_group_status"] = data["SubnetGroupStatus"]
    if data.get("Subnets") is not None:
        import capo_database_migration_service.types.subnet_list

        out["subnets"] = (
            capo_database_migration_service.types.subnet_list._deserialize_aws_json_1_1(
                data["Subnets"]
            )
        )
    if data.get("SupportedNetworkTypes") is not None:
        import capo_database_migration_service.types.string_list

        out["supported_network_types"] = (
            capo_database_migration_service.types.string_list._deserialize_aws_json_1_1(
                data["SupportedNetworkTypes"]
            )
        )
    if data.get("IsReadOnly") is not None:
        out["is_read_only"] = data["IsReadOnly"]
    return out
