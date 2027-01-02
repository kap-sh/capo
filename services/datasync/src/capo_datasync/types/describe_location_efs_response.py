"""Generated from Smithy shape ``com.amazonaws.datasync#DescribeLocationEfsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.ec2_config
    import capo_datasync.types.efs_access_point_arn
    import capo_datasync.types.efs_in_transit_encryption
    import capo_datasync.types.iam_role_arn
    import capo_datasync.types.location_arn
    import capo_datasync.types.location_uri
    import capo_datasync.types.time


class DescribeLocationEfsResponse(TypedDict, closed=True):
    location_arn: NotRequired["capo_datasync.types.location_arn.LocationArn"]
    """<p>The ARN of the Amazon EFS file system location.</p>"""
    location_uri: NotRequired["capo_datasync.types.location_uri.LocationUri"]
    """<p>The URL of the Amazon EFS file system location.</p>"""
    ec2_config: NotRequired["capo_datasync.types.ec2_config.Ec2Config"]
    creation_time: NotRequired["capo_datasync.types.time.Time"]
    """<p>The time that the location was created.</p>"""
    access_point_arn: NotRequired[
        "capo_datasync.types.efs_access_point_arn.EfsAccessPointArn"
    ]
    """<p>The ARN of the access point that DataSync uses to access the Amazon EFS file system.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam">Accessing restricted file systems</a>.</p>"""
    file_system_access_role_arn: NotRequired[
        "capo_datasync.types.iam_role_arn.IamRoleArn"
    ]
    """<p>The Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file system.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam-role">Creating a DataSync IAM role for file system access</a>.</p>"""
    in_transit_encryption: NotRequired[
        "capo_datasync.types.efs_in_transit_encryption.EfsInTransitEncryption"
    ]
    """<p>Indicates whether DataSync uses Transport Layer Security (TLS) encryption when transferring data to or from the Amazon EFS file system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeLocationEfsResponse:
    out: DescribeLocationEfsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LocationArn") is not None:
        out["location_arn"] = data["LocationArn"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("Ec2Config") is not None:
        import capo_datasync.types.ec2_config

        out["ec2_config"] = capo_datasync.types.ec2_config._deserialize_aws_json_1_1(
            data["Ec2Config"]
        )
    if data.get("CreationTime") is not None:
        import capo_datasync.types.time

        out["creation_time"] = capo_datasync.types.time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("AccessPointArn") is not None:
        out["access_point_arn"] = data["AccessPointArn"]
    if data.get("FileSystemAccessRoleArn") is not None:
        out["file_system_access_role_arn"] = data["FileSystemAccessRoleArn"]
    if data.get("InTransitEncryption") is not None:
        import capo_datasync.types.efs_in_transit_encryption

        out["in_transit_encryption"] = (
            capo_datasync.types.efs_in_transit_encryption._deserialize_aws_json_1_1(
                data["InTransitEncryption"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeLocationEfsResponse:
    out: DescribeLocationEfsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LocationArn") is not None:
        out["location_arn"] = data["LocationArn"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("Ec2Config") is not None:
        import capo_datasync.types.ec2_config

        out["ec2_config"] = capo_datasync.types.ec2_config._deserialize_cbor(
            data["Ec2Config"]
        )
    if data.get("CreationTime") is not None:
        import capo_datasync.types.time

        out["creation_time"] = capo_datasync.types.time._deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("AccessPointArn") is not None:
        out["access_point_arn"] = data["AccessPointArn"]
    if data.get("FileSystemAccessRoleArn") is not None:
        out["file_system_access_role_arn"] = data["FileSystemAccessRoleArn"]
    if data.get("InTransitEncryption") is not None:
        import capo_datasync.types.efs_in_transit_encryption

        out["in_transit_encryption"] = (
            capo_datasync.types.efs_in_transit_encryption._deserialize_cbor(
                data["InTransitEncryption"]
            )
        )
    return out
