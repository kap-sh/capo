"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DeliverySource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.delivery_source_configuration
    import capo_cloudwatch_logs.types.delivery_source_name
    import capo_cloudwatch_logs.types.delivery_source_status
    import capo_cloudwatch_logs.types.delivery_source_status_reason
    import capo_cloudwatch_logs.types.log_type
    import capo_cloudwatch_logs.types.resource_arns
    import capo_cloudwatch_logs.types.service
    import capo_cloudwatch_logs.types.tags


class DeliverySource(TypedDict, closed=True):
    name: NotRequired[
        "capo_cloudwatch_logs.types.delivery_source_name.DeliverySourceName"
    ]
    """<p>The unique name of the delivery source.</p>"""
    arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies this delivery source.</p>"""
    resource_arns: NotRequired["capo_cloudwatch_logs.types.resource_arns.ResourceArns"]
    """<p>This array contains the ARN of the Amazon Web Services resource that sends logs and is represented by this delivery source. Currently, only one ARN can be in the array.</p>"""
    service: NotRequired["capo_cloudwatch_logs.types.service.Service"]
    """<p>The Amazon Web Services service that is sending logs.</p>"""
    log_type: NotRequired["capo_cloudwatch_logs.types.log_type.LogType"]
    """<p>The type of log that the source is sending. For valid values for this parameter, see the documentation for the source service.</p>"""
    tags: NotRequired["capo_cloudwatch_logs.types.tags.Tags"]
    """<p>The tags that have been assigned to this delivery source.</p>"""
    delivery_source_configuration: NotRequired[
        "capo_cloudwatch_logs.types.delivery_source_configuration.DeliverySourceConfiguration"
    ]
    """<p>The map of key-value pairs that configure the delivery source.</p>"""
    status: NotRequired[
        "capo_cloudwatch_logs.types.delivery_source_status.DeliverySourceStatus"
    ]
    """<p>The status of the delivery source. A delivery source can have the status <code>ACTIVE</code> or <code>INACTIVE</code>. Note: This value is defined for selective log types.</p>"""
    status_reason: NotRequired[
        "capo_cloudwatch_logs.types.delivery_source_status_reason.DeliverySourceStatusReason"
    ]
    """<p>The reason for the status of the delivery source. A status reason of <code>RESOURCE_DELETED</code> indicates that the resource associated with the delivery source has been deleted. Note: This value is defined for selective log types.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeliverySource:
    out: DeliverySource = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("resourceArns") is not None:
        import capo_cloudwatch_logs.types.resource_arns

        out["resource_arns"] = (
            capo_cloudwatch_logs.types.resource_arns._deserialize_aws_json_1_1(
                data["resourceArns"]
            )
        )
    if data.get("service") is not None:
        out["service"] = data["service"]
    if data.get("logType") is not None:
        out["log_type"] = data["logType"]
    if data.get("tags") is not None:
        import capo_cloudwatch_logs.types.tags

        out["tags"] = capo_cloudwatch_logs.types.tags._deserialize_aws_json_1_1(
            data["tags"]
        )
    if data.get("deliverySourceConfiguration") is not None:
        import capo_cloudwatch_logs.types.delivery_source_configuration

        out["delivery_source_configuration"] = (
            capo_cloudwatch_logs.types.delivery_source_configuration._deserialize_aws_json_1_1(
                data["deliverySourceConfiguration"]
            )
        )
    if data.get("status") is not None:
        import capo_cloudwatch_logs.types.delivery_source_status

        out["status"] = (
            capo_cloudwatch_logs.types.delivery_source_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        import capo_cloudwatch_logs.types.delivery_source_status_reason

        out["status_reason"] = (
            capo_cloudwatch_logs.types.delivery_source_status_reason._deserialize_aws_json_1_1(
                data["statusReason"]
            )
        )
    return out
