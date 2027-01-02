"""Generated from Smithy shape ``com.amazonaws.mediastore#Container``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.container_access_logging_enabled
    import capo_mediastore.types.container_arn
    import capo_mediastore.types.container_name
    import capo_mediastore.types.container_status
    import capo_mediastore.types.endpoint
    import capo_mediastore.types.time_stamp


class Container(TypedDict, closed=True):
    endpoint: NotRequired["capo_mediastore.types.endpoint.Endpoint"]
    """<p>The DNS endpoint of the container. Use the endpoint to identify the specific container when sending requests to the data plane. The service assigns this value when the container is created. Once the value has been assigned, it does not change.</p>"""
    creation_time: NotRequired["capo_mediastore.types.time_stamp.TimeStamp"]
    """<p>Unix timestamp.</p>"""
    arn: NotRequired["capo_mediastore.types.container_arn.ContainerARN"]
    """<p>The Amazon Resource Name (ARN) of the container. The ARN has the following format:</p> <p>arn:aws:<region>:<account that owns this container>:container/<name of container> </p> <p>For example: arn:aws:mediastore:us-west-2:111122223333:container/movies </p>"""
    name: NotRequired["capo_mediastore.types.container_name.ContainerName"]
    """<p>The name of the container.</p>"""
    status: NotRequired["capo_mediastore.types.container_status.ContainerStatus"]
    """<p>The status of container creation or deletion. The status is one of the following: <code>CREATING</code>, <code>ACTIVE</code>, or <code>DELETING</code>. While the service is creating the container, the status is <code>CREATING</code>. When the endpoint is available, the status changes to <code>ACTIVE</code>.</p>"""
    access_logging_enabled: NotRequired[
        "capo_mediastore.types.container_access_logging_enabled.ContainerAccessLoggingEnabled"
    ]
    """<p>The state of access logging on the container. This value is <code>false</code> by default, indicating that AWS Elemental MediaStore does not send access logs to Amazon CloudWatch Logs. When you enable access logging on the container, MediaStore changes this value to <code>true</code>, indicating that the service delivers access logs for objects stored in that container to CloudWatch Logs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Container:
    out: Container = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    if data.get("CreationTime") is not None:
        import capo_mediastore.types.time_stamp

        out["creation_time"] = (
            capo_mediastore.types.time_stamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_mediastore.types.container_status

        out["status"] = (
            capo_mediastore.types.container_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("AccessLoggingEnabled") is not None:
        out["access_logging_enabled"] = data["AccessLoggingEnabled"]
    return out
