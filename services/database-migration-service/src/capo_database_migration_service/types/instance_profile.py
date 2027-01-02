"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#InstanceProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.iso8601_date_time
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.string_list


class InstanceProfile(TypedDict, closed=True):
    instance_profile_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) string that uniquely identifies the instance profile.</p>"""
    availability_zone: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Availability Zone where the instance profile runs.</p>"""
    kms_key_arn: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the KMS key that is used to encrypt the connection parameters for the instance profile.</p> <p>If you don't specify a value for the <code>KmsKeyArn</code> parameter, then DMS uses an Amazon Web Services owned encryption key to encrypt your resources.</p>"""
    publicly_accessible: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies the accessibility options for the instance profile. A value of <code>true</code> represents an instance profile with a public IP address. A value of <code>false</code> represents an instance profile with a private IP address. The default value is <code>true</code>.</p>"""
    network_type: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>Specifies the network type for the instance profile. A value of <code>IPV4</code> represents an instance profile with IPv4 network type and only supports IPv4 addressing. A value of <code>IPV6</code> represents an instance profile with IPv6 network type and only supports IPv6 addressing. A value of <code>DUAL</code> represents an instance profile with dual network type that supports IPv4 and IPv6 addressing.</p>"""
    instance_profile_name: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The user-friendly name for the instance profile.</p>"""
    description: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>A description of the instance profile. Descriptions can have up to 31 characters. A description can contain only ASCII letters, digits, and hyphens ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter.</p>"""
    instance_profile_creation_time: NotRequired[
        "capo_database_migration_service.types.iso8601_date_time.Iso8601DateTime"
    ]
    """<p>The time the instance profile was created.</p>"""
    subnet_group_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The identifier of the subnet group that is associated with the instance profile.</p>"""
    vpc_security_groups: NotRequired[
        "capo_database_migration_service.types.string_list.StringList"
    ]
    """<p>The VPC security groups that are used with the instance profile. The VPC security group must work with the VPC containing the instance profile.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceProfile:
    out: InstanceProfile = {}  # type: ignore[typeddict-item]
    if data.get("InstanceProfileArn") is not None:
        out["instance_profile_arn"] = data["InstanceProfileArn"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    if data.get("PubliclyAccessible") is not None:
        out["publicly_accessible"] = data["PubliclyAccessible"]
    if data.get("NetworkType") is not None:
        out["network_type"] = data["NetworkType"]
    if data.get("InstanceProfileName") is not None:
        out["instance_profile_name"] = data["InstanceProfileName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("InstanceProfileCreationTime") is not None:
        import capo_database_migration_service.types.iso8601_date_time

        out["instance_profile_creation_time"] = (
            capo_database_migration_service.types.iso8601_date_time._deserialize_aws_json_1_1(
                data["InstanceProfileCreationTime"]
            )
        )
    if data.get("SubnetGroupIdentifier") is not None:
        out["subnet_group_identifier"] = data["SubnetGroupIdentifier"]
    if data.get("VpcSecurityGroups") is not None:
        import capo_database_migration_service.types.string_list

        out["vpc_security_groups"] = (
            capo_database_migration_service.types.string_list._deserialize_aws_json_1_1(
                data["VpcSecurityGroups"]
            )
        )
    return out
