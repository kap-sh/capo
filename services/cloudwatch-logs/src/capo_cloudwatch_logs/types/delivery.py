"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#Delivery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.delivery_destination_type
    import capo_cloudwatch_logs.types.delivery_id
    import capo_cloudwatch_logs.types.delivery_source_name
    import capo_cloudwatch_logs.types.field_delimiter
    import capo_cloudwatch_logs.types.record_fields
    import capo_cloudwatch_logs.types.s3_delivery_configuration
    import capo_cloudwatch_logs.types.tags


class Delivery(TypedDict, closed=True):
    id: NotRequired["capo_cloudwatch_logs.types.delivery_id.DeliveryId"]
    """<p>The unique ID that identifies this delivery in your account.</p>"""
    arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies this delivery.</p>"""
    delivery_source_name: NotRequired[
        "capo_cloudwatch_logs.types.delivery_source_name.DeliverySourceName"
    ]
    """<p>The name of the delivery source that is associated with this delivery.</p>"""
    delivery_destination_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the delivery destination that is associated with this delivery.</p>"""
    delivery_destination_type: NotRequired[
        "capo_cloudwatch_logs.types.delivery_destination_type.DeliveryDestinationType"
    ]
    """<p>Displays whether the delivery destination associated with this delivery is CloudWatch Logs, Amazon S3, Firehose, or X-Ray.</p>"""
    record_fields: NotRequired["capo_cloudwatch_logs.types.record_fields.RecordFields"]
    """<p>The record fields used in this delivery.</p>"""
    field_delimiter: NotRequired[
        "capo_cloudwatch_logs.types.field_delimiter.FieldDelimiter"
    ]
    """<p>The field delimiter that is used between record fields when the final output format of a delivery is in <code>Plain</code>, <code>W3C</code>, or <code>Raw</code> format.</p>"""
    s3_delivery_configuration: NotRequired[
        "capo_cloudwatch_logs.types.s3_delivery_configuration.S3DeliveryConfiguration"
    ]
    """<p>This structure contains delivery configurations that apply only when the delivery destination resource is an S3 bucket.</p>"""
    tags: NotRequired["capo_cloudwatch_logs.types.tags.Tags"]
    """<p>The tags that have been assigned to this delivery.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Delivery:
    out: Delivery = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("deliverySourceName") is not None:
        out["delivery_source_name"] = data["deliverySourceName"]
    if data.get("deliveryDestinationArn") is not None:
        out["delivery_destination_arn"] = data["deliveryDestinationArn"]
    if data.get("deliveryDestinationType") is not None:
        import capo_cloudwatch_logs.types.delivery_destination_type

        out["delivery_destination_type"] = (
            capo_cloudwatch_logs.types.delivery_destination_type._deserialize_aws_json_1_1(
                data["deliveryDestinationType"]
            )
        )
    if data.get("recordFields") is not None:
        import capo_cloudwatch_logs.types.record_fields

        out["record_fields"] = (
            capo_cloudwatch_logs.types.record_fields._deserialize_aws_json_1_1(
                data["recordFields"]
            )
        )
    if data.get("fieldDelimiter") is not None:
        out["field_delimiter"] = data["fieldDelimiter"]
    if data.get("s3DeliveryConfiguration") is not None:
        import capo_cloudwatch_logs.types.s3_delivery_configuration

        out["s3_delivery_configuration"] = (
            capo_cloudwatch_logs.types.s3_delivery_configuration._deserialize_aws_json_1_1(
                data["s3DeliveryConfiguration"]
            )
        )
    if data.get("tags") is not None:
        import capo_cloudwatch_logs.types.tags

        out["tags"] = capo_cloudwatch_logs.types.tags._deserialize_aws_json_1_1(
            data["tags"]
        )
    return out
