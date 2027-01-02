"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelingJobInputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.labeling_job_data_attributes
    import capo_sagemaker.types.labeling_job_data_source


class LabelingJobInputConfig(TypedDict, closed=True):
    data_source: NotRequired[
        "capo_sagemaker.types.labeling_job_data_source.LabelingJobDataSource"
    ]
    """<p>The location of the input data.</p>"""
    data_attributes: NotRequired[
        "capo_sagemaker.types.labeling_job_data_attributes.LabelingJobDataAttributes"
    ]
    """<p>Attributes of the data specified by the customer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LabelingJobInputConfig) -> dict:
    out: dict = {}
    if "data_source" in value:
        import capo_sagemaker.types.labeling_job_data_source

        out["DataSource"] = (
            capo_sagemaker.types.labeling_job_data_source._serialize_aws_json_1_1(
                value["data_source"]
            )
        )
    if "data_attributes" in value:
        import capo_sagemaker.types.labeling_job_data_attributes

        out["DataAttributes"] = (
            capo_sagemaker.types.labeling_job_data_attributes._serialize_aws_json_1_1(
                value["data_attributes"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LabelingJobInputConfig:
    out: LabelingJobInputConfig = {}  # type: ignore[typeddict-item]
    if data.get("DataSource") is not None:
        import capo_sagemaker.types.labeling_job_data_source

        out["data_source"] = (
            capo_sagemaker.types.labeling_job_data_source._deserialize_aws_json_1_1(
                data["DataSource"]
            )
        )
    if data.get("DataAttributes") is not None:
        import capo_sagemaker.types.labeling_job_data_attributes

        out["data_attributes"] = (
            capo_sagemaker.types.labeling_job_data_attributes._deserialize_aws_json_1_1(
                data["DataAttributes"]
            )
        )
    return out
