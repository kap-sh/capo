"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_log_cloud_watch_logs_destination_options
    import capo_ec2.types.verified_access_log_kinesis_data_firehose_destination_options
    import capo_ec2.types.verified_access_log_s3_destination_options


class VerifiedAccessLogOptions(TypedDict, closed=True):
    s3: NotRequired[
        "capo_ec2.types.verified_access_log_s3_destination_options.VerifiedAccessLogS3DestinationOptions"
    ]
    """<p>Sends Verified Access logs to Amazon S3.</p>"""
    cloud_watch_logs: NotRequired[
        "capo_ec2.types.verified_access_log_cloud_watch_logs_destination_options.VerifiedAccessLogCloudWatchLogsDestinationOptions"
    ]
    """<p>Sends Verified Access logs to CloudWatch Logs.</p>"""
    kinesis_data_firehose: NotRequired[
        "capo_ec2.types.verified_access_log_kinesis_data_firehose_destination_options.VerifiedAccessLogKinesisDataFirehoseDestinationOptions"
    ]
    """<p>Sends Verified Access logs to Kinesis.</p>"""
    log_version: NotRequired["capo_ec2.types.string.String"]
    """<p>The logging version.</p> <p>Valid values: <code>ocsf-0.1</code> | <code>ocsf-1.0.0-rc.2</code> </p>"""
    include_trust_context: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to include trust data sent by trust providers in the logs.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VerifiedAccessLogOptions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "s3" in value:
        import capo_ec2.types.verified_access_log_s3_destination_options

        capo_ec2.types.verified_access_log_s3_destination_options._serialize_ec2_query(
            value["s3"], pairs, f"{key_prefix}S3"
        )
    if "cloud_watch_logs" in value:
        import capo_ec2.types.verified_access_log_cloud_watch_logs_destination_options

        capo_ec2.types.verified_access_log_cloud_watch_logs_destination_options._serialize_ec2_query(
            value["cloud_watch_logs"], pairs, f"{key_prefix}CloudWatchLogs"
        )
    if "kinesis_data_firehose" in value:
        import capo_ec2.types.verified_access_log_kinesis_data_firehose_destination_options

        capo_ec2.types.verified_access_log_kinesis_data_firehose_destination_options._serialize_ec2_query(
            value["kinesis_data_firehose"], pairs, f"{key_prefix}KinesisDataFirehose"
        )
    if "log_version" in value:
        pairs.append((f"{key_prefix}LogVersion", str(value["log_version"])))
    if "include_trust_context" in value:
        pairs.append(
            (
                f"{key_prefix}IncludeTrustContext",
                "true" if value["include_trust_context"] else "false",
            )
        )
