"""Generated from Smithy shape ``com.amazonaws.firehose#DynamicPartitioningConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.boolean_object
    import capo_firehose.types.retry_options


class DynamicPartitioningConfiguration(TypedDict, closed=True):
    retry_options: NotRequired["capo_firehose.types.retry_options.RetryOptions"]
    """<p>The retry behavior in case Firehose is unable to deliver data to an Amazon S3 prefix.</p>"""
    enabled: NotRequired["capo_firehose.types.boolean_object.BooleanObject"]
    """<p>Specifies that the dynamic partitioning is enabled for this Firehose stream.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DynamicPartitioningConfiguration) -> dict:
    out: dict = {}
    if "retry_options" in value:
        import capo_firehose.types.retry_options

        out["RetryOptions"] = capo_firehose.types.retry_options._serialize_aws_json_1_1(
            value["retry_options"]
        )
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> DynamicPartitioningConfiguration:
    out: DynamicPartitioningConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RetryOptions") is not None:
        import capo_firehose.types.retry_options

        out["retry_options"] = (
            capo_firehose.types.retry_options._deserialize_aws_json_1_1(
                data["RetryOptions"]
            )
        )
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
