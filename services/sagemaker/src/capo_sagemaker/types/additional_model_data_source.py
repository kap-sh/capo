"""Generated from Smithy shape ``com.amazonaws.sagemaker#AdditionalModelDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.additional_model_channel_name
    import capo_sagemaker.types.s3_model_data_source


class AdditionalModelDataSource(TypedDict, closed=True):
    channel_name: NotRequired[
        "capo_sagemaker.types.additional_model_channel_name.AdditionalModelChannelName"
    ]
    """<p>A custom name for this <code>AdditionalModelDataSource</code> object.</p>"""
    s3_data_source: NotRequired[
        "capo_sagemaker.types.s3_model_data_source.S3ModelDataSource"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdditionalModelDataSource) -> dict:
    out: dict = {}
    if "channel_name" in value:
        out["ChannelName"] = value["channel_name"]
    if "s3_data_source" in value:
        import capo_sagemaker.types.s3_model_data_source

        out["S3DataSource"] = (
            capo_sagemaker.types.s3_model_data_source._serialize_aws_json_1_1(
                value["s3_data_source"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AdditionalModelDataSource:
    out: AdditionalModelDataSource = {}  # type: ignore[typeddict-item]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    if data.get("S3DataSource") is not None:
        import capo_sagemaker.types.s3_model_data_source

        out["s3_data_source"] = (
            capo_sagemaker.types.s3_model_data_source._deserialize_aws_json_1_1(
                data["S3DataSource"]
            )
        )
    return out
