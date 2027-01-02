"""Generated from Smithy shape ``com.amazonaws.datasync#DescribeLocationS3Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.agent_arn_list
    import capo_datasync.types.location_arn
    import capo_datasync.types.location_uri
    import capo_datasync.types.s3_config
    import capo_datasync.types.s3_storage_class
    import capo_datasync.types.time


class DescribeLocationS3Response(TypedDict, closed=True):
    location_arn: NotRequired["capo_datasync.types.location_arn.LocationArn"]
    """<p>The ARN of the Amazon S3 location.</p>"""
    location_uri: NotRequired["capo_datasync.types.location_uri.LocationUri"]
    """<p>The URL of the Amazon S3 location that was described.</p>"""
    s3_storage_class: NotRequired["capo_datasync.types.s3_storage_class.S3StorageClass"]
    """<p>When Amazon S3 is a destination location, this is the storage class that you chose for your objects.</p> <p>Some storage classes have behaviors that can affect your Amazon S3 storage costs. For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes">Storage class considerations with Amazon S3 transfers</a>.</p>"""
    s3_config: NotRequired["capo_datasync.types.s3_config.S3Config"]
    agent_arns: NotRequired["capo_datasync.types.agent_arn_list.AgentArnList"]
    """<p>The ARNs of the DataSync agents deployed on your Outpost when using working with Amazon S3 on Outposts.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/deploy-agents.html#outposts-agent">Deploy your DataSync agent on Outposts</a>.</p>"""
    creation_time: NotRequired["capo_datasync.types.time.Time"]
    """<p>The time that the Amazon S3 location was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeLocationS3Response:
    out: DescribeLocationS3Response = {}  # type: ignore[typeddict-item]
    if data.get("LocationArn") is not None:
        out["location_arn"] = data["LocationArn"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("S3StorageClass") is not None:
        import capo_datasync.types.s3_storage_class

        out["s3_storage_class"] = (
            capo_datasync.types.s3_storage_class._deserialize_aws_json_1_1(
                data["S3StorageClass"]
            )
        )
    if data.get("S3Config") is not None:
        import capo_datasync.types.s3_config

        out["s3_config"] = capo_datasync.types.s3_config._deserialize_aws_json_1_1(
            data["S3Config"]
        )
    if data.get("AgentArns") is not None:
        import capo_datasync.types.agent_arn_list

        out["agent_arns"] = (
            capo_datasync.types.agent_arn_list._deserialize_aws_json_1_1(
                data["AgentArns"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_datasync.types.time

        out["creation_time"] = capo_datasync.types.time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeLocationS3Response:
    out: DescribeLocationS3Response = {}  # type: ignore[typeddict-item]
    if data.get("LocationArn") is not None:
        out["location_arn"] = data["LocationArn"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("S3StorageClass") is not None:
        import capo_datasync.types.s3_storage_class

        out["s3_storage_class"] = (
            capo_datasync.types.s3_storage_class._deserialize_cbor(
                data["S3StorageClass"]
            )
        )
    if data.get("S3Config") is not None:
        import capo_datasync.types.s3_config

        out["s3_config"] = capo_datasync.types.s3_config._deserialize_cbor(
            data["S3Config"]
        )
    if data.get("AgentArns") is not None:
        import capo_datasync.types.agent_arn_list

        out["agent_arns"] = capo_datasync.types.agent_arn_list._deserialize_cbor(
            data["AgentArns"]
        )
    if data.get("CreationTime") is not None:
        import capo_datasync.types.time

        out["creation_time"] = capo_datasync.types.time._deserialize_cbor(
            data["CreationTime"]
        )
    return out
