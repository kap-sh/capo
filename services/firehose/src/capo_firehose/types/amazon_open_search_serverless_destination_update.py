"""Generated from Smithy shape ``com.amazonaws.firehose#AmazonOpenSearchServerlessDestinationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.amazon_open_search_serverless_buffering_hints
    import capo_firehose.types.amazon_open_search_serverless_collection_endpoint
    import capo_firehose.types.amazon_open_search_serverless_index_name
    import capo_firehose.types.amazon_open_search_serverless_retry_options
    import capo_firehose.types.cloud_watch_logging_options
    import capo_firehose.types.processing_configuration
    import capo_firehose.types.role_arn
    import capo_firehose.types.s3_destination_update


class AmazonOpenSearchServerlessDestinationUpdate(TypedDict, closed=True):
    role_arn: NotRequired["capo_firehose.types.role_arn.RoleARN"]
    """<p>The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Serverless offering for Amazon OpenSearch Service Configuration API and for indexing documents.</p>"""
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
    """<p>The buffering options. If no value is specified, AmazonopensearchBufferingHints object default values are used.</p>"""
    retry_options: NotRequired[
        "capo_firehose.types.amazon_open_search_serverless_retry_options.AmazonOpenSearchServerlessRetryOptions"
    ]
    """<p>The retry behavior in case Firehose is unable to deliver documents to the Serverless offering for Amazon OpenSearch Service. The default value is 300 (5 minutes).</p>"""
    s3_update: NotRequired[
        "capo_firehose.types.s3_destination_update.S3DestinationUpdate"
    ]
    processing_configuration: NotRequired[
        "capo_firehose.types.processing_configuration.ProcessingConfiguration"
    ]
    cloud_watch_logging_options: NotRequired[
        "capo_firehose.types.cloud_watch_logging_options.CloudWatchLoggingOptions"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AmazonOpenSearchServerlessDestinationUpdate) -> dict:
    out: dict = {}
    if "role_arn" in value:
        out["RoleARN"] = value["role_arn"]
    if "collection_endpoint" in value:
        out["CollectionEndpoint"] = value["collection_endpoint"]
    if "index_name" in value:
        out["IndexName"] = value["index_name"]
    if "buffering_hints" in value:
        import capo_firehose.types.amazon_open_search_serverless_buffering_hints

        out["BufferingHints"] = (
            capo_firehose.types.amazon_open_search_serverless_buffering_hints._serialize_aws_json_1_1(
                value["buffering_hints"]
            )
        )
    if "retry_options" in value:
        import capo_firehose.types.amazon_open_search_serverless_retry_options

        out["RetryOptions"] = (
            capo_firehose.types.amazon_open_search_serverless_retry_options._serialize_aws_json_1_1(
                value["retry_options"]
            )
        )
    if "s3_update" in value:
        import capo_firehose.types.s3_destination_update

        out["S3Update"] = (
            capo_firehose.types.s3_destination_update._serialize_aws_json_1_1(
                value["s3_update"]
            )
        )
    if "processing_configuration" in value:
        import capo_firehose.types.processing_configuration

        out["ProcessingConfiguration"] = (
            capo_firehose.types.processing_configuration._serialize_aws_json_1_1(
                value["processing_configuration"]
            )
        )
    if "cloud_watch_logging_options" in value:
        import capo_firehose.types.cloud_watch_logging_options

        out["CloudWatchLoggingOptions"] = (
            capo_firehose.types.cloud_watch_logging_options._serialize_aws_json_1_1(
                value["cloud_watch_logging_options"]
            )
        )
    return out
