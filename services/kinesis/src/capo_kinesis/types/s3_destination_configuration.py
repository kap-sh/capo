"""Generated from Smithy shape ``com.amazonaws.kinesis#S3DestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.data_freshness_in_seconds
    import capo_kinesis.types.dead_letter_queue_s3_configuration
    import capo_kinesis.types.s3_storage_configuration


class S3DestinationConfiguration(TypedDict, closed=True):
    data_freshness_in_seconds: NotRequired[
        "capo_kinesis.types.data_freshness_in_seconds.DataFreshnessInSeconds"
    ]
    """<p>The maximum age, in seconds, of undelivered data before the channel delivers it to the destination. The default value is 300 seconds.</p>"""
    dead_letter_queue_s3_configuration: NotRequired[
        "capo_kinesis.types.dead_letter_queue_s3_configuration.DeadLetterQueueS3Configuration"
    ]
    """<p>The dead-letter queue configuration for records that cannot be delivered. Optional for general purpose Amazon S3 destinations. If not specified, it defaults to the destination bucket with an error prefix.</p>"""
    storage_configuration: (
        "capo_kinesis.types.s3_storage_configuration.S3StorageConfiguration"
    )
    """<p>The Amazon S3 storage configuration for the channel.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3DestinationConfiguration) -> dict:
    out: dict = {}
    if "data_freshness_in_seconds" in value:
        out["DataFreshnessInSeconds"] = value["data_freshness_in_seconds"]
    if "dead_letter_queue_s3_configuration" in value:
        import capo_kinesis.types.dead_letter_queue_s3_configuration

        out["DeadLetterQueueS3Configuration"] = (
            capo_kinesis.types.dead_letter_queue_s3_configuration._serialize_aws_json_1_1(
                value["dead_letter_queue_s3_configuration"]
            )
        )
    import capo_kinesis.types.s3_storage_configuration

    out["StorageConfiguration"] = (
        capo_kinesis.types.s3_storage_configuration._serialize_aws_json_1_1(
            value["storage_configuration"]
        )
    )
    return out
