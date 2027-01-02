"""Generated from Smithy shape ``com.amazonaws.firehose#S3DestinationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.bucket_arn
    import capo_firehose.types.buffering_hints
    import capo_firehose.types.cloud_watch_logging_options
    import capo_firehose.types.compression_format
    import capo_firehose.types.encryption_configuration
    import capo_firehose.types.error_output_prefix
    import capo_firehose.types.prefix
    import capo_firehose.types.role_arn


class S3DestinationUpdate(TypedDict, closed=True):
    role_arn: NotRequired["capo_firehose.types.role_arn.RoleARN"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a>.</p>"""
    bucket_arn: NotRequired["capo_firehose.types.bucket_arn.BucketARN"]
    """<p>The ARN of the S3 bucket. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a>.</p>"""
    prefix: NotRequired["capo_firehose.types.prefix.Prefix"]
    """<p>The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in <a href="https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html">Custom Prefixes for Amazon S3 Objects</a>.</p>"""
    error_output_prefix: NotRequired[
        "capo_firehose.types.error_output_prefix.ErrorOutputPrefix"
    ]
    """<p>A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see <a href="https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html">Custom Prefixes for Amazon S3 Objects</a>.</p>"""
    buffering_hints: NotRequired["capo_firehose.types.buffering_hints.BufferingHints"]
    """<p>The buffering option. If no value is specified, <code>BufferingHints</code> object default values are used.</p>"""
    compression_format: NotRequired[
        "capo_firehose.types.compression_format.CompressionFormat"
    ]
    """<p>The compression format. If no value is specified, the default is <code>UNCOMPRESSED</code>.</p> <p>The compression formats <code>SNAPPY</code> or <code>ZIP</code> cannot be specified for Amazon Redshift destinations because they are not supported by the Amazon Redshift <code>COPY</code> operation that reads from the S3 bucket.</p>"""
    encryption_configuration: NotRequired[
        "capo_firehose.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The encryption configuration. If no value is specified, the default is no encryption.</p>"""
    cloud_watch_logging_options: NotRequired[
        "capo_firehose.types.cloud_watch_logging_options.CloudWatchLoggingOptions"
    ]
    """<p>The CloudWatch logging options for your Firehose stream.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3DestinationUpdate) -> dict:
    out: dict = {}
    if "role_arn" in value:
        out["RoleARN"] = value["role_arn"]
    if "bucket_arn" in value:
        out["BucketARN"] = value["bucket_arn"]
    if "prefix" in value:
        out["Prefix"] = value["prefix"]
    if "error_output_prefix" in value:
        out["ErrorOutputPrefix"] = value["error_output_prefix"]
    if "buffering_hints" in value:
        import capo_firehose.types.buffering_hints

        out["BufferingHints"] = (
            capo_firehose.types.buffering_hints._serialize_aws_json_1_1(
                value["buffering_hints"]
            )
        )
    if "compression_format" in value:
        import capo_firehose.types.compression_format

        out["CompressionFormat"] = (
            capo_firehose.types.compression_format._serialize_aws_json_1_1(
                value["compression_format"]
            )
        )
    if "encryption_configuration" in value:
        import capo_firehose.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_firehose.types.encryption_configuration._serialize_aws_json_1_1(
                value["encryption_configuration"]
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
