"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#DataModelConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.data_model
    import capo_timestream_write.types.data_model_s3_configuration


class DataModelConfiguration(TypedDict, closed=True):
    data_model: NotRequired["capo_timestream_write.types.data_model.DataModel"]
    """<p></p>"""
    data_model_s3_configuration: NotRequired[
        "capo_timestream_write.types.data_model_s3_configuration.DataModelS3Configuration"
    ]
    """<p></p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DataModelConfiguration) -> dict:
    out: dict = {}
    if "data_model" in value:
        import capo_timestream_write.types.data_model

        out["DataModel"] = (
            capo_timestream_write.types.data_model._serialize_aws_json_1_0(
                value["data_model"]
            )
        )
    if "data_model_s3_configuration" in value:
        import capo_timestream_write.types.data_model_s3_configuration

        out["DataModelS3Configuration"] = (
            capo_timestream_write.types.data_model_s3_configuration._serialize_aws_json_1_0(
                value["data_model_s3_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> DataModelConfiguration:
    out: DataModelConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DataModel") is not None:
        import capo_timestream_write.types.data_model

        out["data_model"] = (
            capo_timestream_write.types.data_model._deserialize_aws_json_1_0(
                data["DataModel"]
            )
        )
    if data.get("DataModelS3Configuration") is not None:
        import capo_timestream_write.types.data_model_s3_configuration

        out["data_model_s3_configuration"] = (
            capo_timestream_write.types.data_model_s3_configuration._deserialize_aws_json_1_0(
                data["DataModelS3Configuration"]
            )
        )
    return out
