"""Generated from Smithy shape ``com.amazonaws.sagemaker#AdditionalS3DataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.additional_s3_data_source_data_type
    import capo_sagemaker.types.compression_type
    import capo_sagemaker.types.s3_uri
    import capo_sagemaker.types.string


class AdditionalS3DataSource(TypedDict, closed=True):
    s3_data_type: NotRequired[
        "capo_sagemaker.types.additional_s3_data_source_data_type.AdditionalS3DataSourceDataType"
    ]
    """<p>The data type of the additional data source that you specify for use in inference or training. </p>"""
    s3_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The uniform resource identifier (URI) used to identify an additional data source used in inference or training.</p>"""
    compression_type: NotRequired[
        "capo_sagemaker.types.compression_type.CompressionType"
    ]
    """<p>The type of compression used for an additional data source used in inference or training. Specify <code>None</code> if your additional data source is not compressed.</p>"""
    e_tag: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The ETag associated with S3 URI.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdditionalS3DataSource) -> dict:
    out: dict = {}
    if "s3_data_type" in value:
        import capo_sagemaker.types.additional_s3_data_source_data_type

        out["S3DataType"] = (
            capo_sagemaker.types.additional_s3_data_source_data_type._serialize_aws_json_1_1(
                value["s3_data_type"]
            )
        )
    if "s3_uri" in value:
        out["S3Uri"] = value["s3_uri"]
    if "compression_type" in value:
        import capo_sagemaker.types.compression_type

        out["CompressionType"] = (
            capo_sagemaker.types.compression_type._serialize_aws_json_1_1(
                value["compression_type"]
            )
        )
    if "e_tag" in value:
        out["ETag"] = value["e_tag"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AdditionalS3DataSource:
    out: AdditionalS3DataSource = {}  # type: ignore[typeddict-item]
    if data.get("S3DataType") is not None:
        import capo_sagemaker.types.additional_s3_data_source_data_type

        out["s3_data_type"] = (
            capo_sagemaker.types.additional_s3_data_source_data_type._deserialize_aws_json_1_1(
                data["S3DataType"]
            )
        )
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    if data.get("CompressionType") is not None:
        import capo_sagemaker.types.compression_type

        out["compression_type"] = (
            capo_sagemaker.types.compression_type._deserialize_aws_json_1_1(
                data["CompressionType"]
            )
        )
    if data.get("ETag") is not None:
        out["e_tag"] = data["ETag"]
    return out
