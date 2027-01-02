"""Generated from Smithy shape ``com.amazonaws.lightsail#MonitoredResourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_arn
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_type


class MonitoredResourceInfo(TypedDict, closed=True):
    arn: NotRequired["capo_lightsail.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the resource being monitored.</p>"""
    name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the Lightsail resource being monitored.</p>"""
    resource_type: NotRequired["capo_lightsail.types.resource_type.ResourceType"]
    """<p>The Lightsail resource type of the resource being monitored.</p> <p>Instances, load balancers, and relational databases are the only Lightsail resources that can currently be monitored by alarms.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoredResourceInfo:
    out: MonitoredResourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.resource_type

        out["resource_type"] = (
            capo_lightsail.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    return out
