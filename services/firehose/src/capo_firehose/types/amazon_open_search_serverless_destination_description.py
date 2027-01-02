"""Generated from Smithy shape ``com.amazonaws.firehose#AmazonOpenSearchServerlessDestinationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.amazon_open_search_serverless_buffering_hints
    import capo_firehose.types.amazon_open_search_serverless_collection_endpoint
    import capo_firehose.types.amazon_open_search_serverless_index_name
    import capo_firehose.types.amazon_open_search_serverless_retry_options
    import capo_firehose.types.amazon_open_search_serverless_s3_backup_mode
    import capo_firehose.types.cloud_watch_logging_options
    import capo_firehose.types.processing_configuration
    import capo_firehose.types.role_arn
    import capo_firehose.types.s3_destination_description
    import capo_firehose.types.vpc_configuration_description


class AmazonOpenSearchServerlessDestinationDescription(TypedDict, closed=True):
    role_arn: NotRequired["capo_firehose.types.role_arn.RoleARN"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services credentials.</p>"""
    collection_endpoint: NotRequired[
        "capo_firehose.types.amazon_open_search_serverless_collection_endpoint.AmazonOpenSearchServerlessCollectionEndpoint"
    ]
    """<p>The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch Service.</p>"""
    index_name: NotRequired[
        "capo_firehose.types.amazon_open_search_serverless_index_name.AmazonOpenSearchServerlessIndexName"
    ]
    """<p>The Serverless offering for Amazon OpenSearch Service index name.</p>"""
    buffering_hints: NotRequired[
        "capo_firehose.types.amazon_open_search_serverless_buffering_hints.AmazonOpenSearchServerlessBufferingHints"
    ]
    """<p>The buffering options.</p>"""
    retry_options: NotRequired[
        "capo_firehose.types.amazon_open_search_serverless_retry_options.AmazonOpenSearchServerlessRetryOptions"
    ]
    """<p>The Serverless offering for Amazon OpenSearch Service retry options.</p>"""
    s3_backup_mode: NotRequired[
        "capo_firehose.types.amazon_open_search_serverless_s3_backup_mode.AmazonOpenSearchServerlessS3BackupMode"
    ]
    """<p>The Amazon S3 backup mode.</p>"""
    s3_destination_description: NotRequired[
        "capo_firehose.types.s3_destination_description.S3DestinationDescription"
    ]
    processing_configuration: NotRequired[
        "capo_firehose.types.processing_configuration.ProcessingConfiguration"
    ]
    cloud_watch_logging_options: NotRequired[
        "capo_firehose.types.cloud_watch_logging_options.CloudWatchLoggingOptions"
    ]
    vpc_configuration_description: NotRequired[
        "capo_firehose.types.vpc_configuration_description.VpcConfigurationDescription"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> AmazonOpenSearchServerlessDestinationDescription:
    out: AmazonOpenSearchServerlessDestinationDescription = {}  # type: ignore[typeddict-item]
    if data.get("RoleARN") is not None:
        out["role_arn"] = data["RoleARN"]
    if data.get("CollectionEndpoint") is not None:
        out["collection_endpoint"] = data["CollectionEndpoint"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("BufferingHints") is not None:
        import capo_firehose.types.amazon_open_search_serverless_buffering_hints

        out["buffering_hints"] = (
            capo_firehose.types.amazon_open_search_serverless_buffering_hints._deserialize_aws_json_1_1(
                data["BufferingHints"]
            )
        )
    if data.get("RetryOptions") is not None:
        import capo_firehose.types.amazon_open_search_serverless_retry_options

        out["retry_options"] = (
            capo_firehose.types.amazon_open_search_serverless_retry_options._deserialize_aws_json_1_1(
                data["RetryOptions"]
            )
        )
    if data.get("S3BackupMode") is not None:
        import capo_firehose.types.amazon_open_search_serverless_s3_backup_mode

        out["s3_backup_mode"] = (
            capo_firehose.types.amazon_open_search_serverless_s3_backup_mode._deserialize_aws_json_1_1(
                data["S3BackupMode"]
            )
        )
    if data.get("S3DestinationDescription") is not None:
        import capo_firehose.types.s3_destination_description

        out["s3_destination_description"] = (
            capo_firehose.types.s3_destination_description._deserialize_aws_json_1_1(
                data["S3DestinationDescription"]
            )
        )
    if data.get("ProcessingConfiguration") is not None:
        import capo_firehose.types.processing_configuration

        out["processing_configuration"] = (
            capo_firehose.types.processing_configuration._deserialize_aws_json_1_1(
                data["ProcessingConfiguration"]
            )
        )
    if data.get("CloudWatchLoggingOptions") is not None:
        import capo_firehose.types.cloud_watch_logging_options

        out["cloud_watch_logging_options"] = (
            capo_firehose.types.cloud_watch_logging_options._deserialize_aws_json_1_1(
                data["CloudWatchLoggingOptions"]
            )
        )
    if data.get("VpcConfigurationDescription") is not None:
        import capo_firehose.types.vpc_configuration_description

        out["vpc_configuration_description"] = (
            capo_firehose.types.vpc_configuration_description._deserialize_aws_json_1_1(
                data["VpcConfigurationDescription"]
            )
        )
    return out
