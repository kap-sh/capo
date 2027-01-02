"""Generated from Smithy shape ``com.amazonaws.rekognition#CreateDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_source
    import capo_rekognition.types.dataset_type
    import capo_rekognition.types.project_arn
    import capo_rekognition.types.tag_map


class CreateDatasetRequest(TypedDict, closed=True):
    dataset_source: NotRequired["capo_rekognition.types.dataset_source.DatasetSource"]
    """<p> The source files for the dataset. You can specify the ARN of an existing dataset or specify the Amazon S3 bucket location of an Amazon Sagemaker format manifest file. If you don't specify <code>datasetSource</code>, an empty dataset is created. To add labeled images to the dataset, You can use the console or call <a>UpdateDatasetEntries</a>. </p>"""
    dataset_type: "capo_rekognition.types.dataset_type.DatasetType"
    """<p> The type of the dataset. Specify <code>TRAIN</code> to create a training dataset. Specify <code>TEST</code> to create a test dataset. </p>"""
    project_arn: "capo_rekognition.types.project_arn.ProjectArn"
    """<p> The ARN of the Amazon Rekognition Custom Labels project to which you want to asssign the dataset. </p>"""
    tags: NotRequired["capo_rekognition.types.tag_map.TagMap"]
    """<p>A set of tags (key-value pairs) that you want to attach to the dataset.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateDatasetRequest) -> dict:
    out: dict = {}
    if "dataset_source" in value:
        import capo_rekognition.types.dataset_source

        out["DatasetSource"] = (
            capo_rekognition.types.dataset_source._serialize_aws_json_1_1(
                value["dataset_source"]
            )
        )
    import capo_rekognition.types.dataset_type

    out["DatasetType"] = capo_rekognition.types.dataset_type._serialize_aws_json_1_1(
        value["dataset_type"]
    )
    out["ProjectArn"] = value["project_arn"]
    if "tags" in value:
        import capo_rekognition.types.tag_map

        out["Tags"] = capo_rekognition.types.tag_map._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
