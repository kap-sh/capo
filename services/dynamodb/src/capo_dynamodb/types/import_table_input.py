"""Generated from Smithy shape ``com.amazonaws.dynamodb#ImportTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.client_token
    import capo_dynamodb.types.input_compression_type
    import capo_dynamodb.types.input_format
    import capo_dynamodb.types.input_format_options
    import capo_dynamodb.types.s3_bucket_source
    import capo_dynamodb.types.table_creation_parameters


class ImportTableInput(TypedDict, closed=True):
    client_token: NotRequired["capo_dynamodb.types.client_token.ClientToken"]
    """<p>Providing a <code>ClientToken</code> makes the call to <code>ImportTableInput</code> idempotent, meaning that multiple identical calls have the same effect as one single call.</p> <p>A client token is valid for 8 hours after the first request that uses it is completed. After 8 hours, any request with the same client token is treated as a new request. Do not resubmit the same request with the same client token for more than 8 hours, or the result might not be idempotent.</p> <p>If you submit a request with the same client token but a change in other parameters within the 8-hour idempotency window, DynamoDB returns an <code>IdempotentParameterMismatch</code> exception.</p>"""
    s3_bucket_source: "capo_dynamodb.types.s3_bucket_source.S3BucketSource"
    """<p> The S3 bucket that provides the source for the import. </p>"""
    input_format: "capo_dynamodb.types.input_format.InputFormat"
    """<p> The format of the source data. Valid values for <code>ImportFormat</code> are <code>CSV</code>, <code>DYNAMODB_JSON</code> or <code>ION</code>. </p>"""
    input_format_options: NotRequired[
        "capo_dynamodb.types.input_format_options.InputFormatOptions"
    ]
    """<p> Additional properties that specify how the input is formatted, </p>"""
    input_compression_type: NotRequired[
        "capo_dynamodb.types.input_compression_type.InputCompressionType"
    ]
    """<p> Type of compression to be used on the input coming from the imported table. </p>"""
    table_creation_parameters: (
        "capo_dynamodb.types.table_creation_parameters.TableCreationParameters"
    )
    """<p>Parameters for the table to import the data into. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ImportTableInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    import capo_dynamodb.types.s3_bucket_source

    out["S3BucketSource"] = (
        capo_dynamodb.types.s3_bucket_source._serialize_aws_json_1_0(
            value["s3_bucket_source"]
        )
    )
    import capo_dynamodb.types.input_format

    out["InputFormat"] = capo_dynamodb.types.input_format._serialize_aws_json_1_0(
        value["input_format"]
    )
    if "input_format_options" in value:
        import capo_dynamodb.types.input_format_options

        out["InputFormatOptions"] = (
            capo_dynamodb.types.input_format_options._serialize_aws_json_1_0(
                value["input_format_options"]
            )
        )
    if "input_compression_type" in value:
        import capo_dynamodb.types.input_compression_type

        out["InputCompressionType"] = (
            capo_dynamodb.types.input_compression_type._serialize_aws_json_1_0(
                value["input_compression_type"]
            )
        )
    import capo_dynamodb.types.table_creation_parameters

    out["TableCreationParameters"] = (
        capo_dynamodb.types.table_creation_parameters._serialize_aws_json_1_0(
            value["table_creation_parameters"]
        )
    )
    return out
