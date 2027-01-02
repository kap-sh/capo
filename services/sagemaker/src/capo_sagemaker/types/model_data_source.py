"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.s3_model_data_source


class ModelDataSource(TypedDict, closed=True):
    s3_data_source: NotRequired[
        "capo_sagemaker.types.s3_model_data_source.S3ModelDataSource"
    ]
    """<p>Specifies the S3 location of ML model data to deploy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelDataSource) -> dict:
    out: dict = {}
    if "s3_data_source" in value:
        import capo_sagemaker.types.s3_model_data_source

        out["S3DataSource"] = (
            capo_sagemaker.types.s3_model_data_source._serialize_aws_json_1_1(
                value["s3_data_source"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelDataSource:
    out: ModelDataSource = {}  # type: ignore[typeddict-item]
    if data.get("S3DataSource") is not None:
        import capo_sagemaker.types.s3_model_data_source

        out["s3_data_source"] = (
            capo_sagemaker.types.s3_model_data_source._deserialize_aws_json_1_1(
                data["S3DataSource"]
            )
        )
    return out
