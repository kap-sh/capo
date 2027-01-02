"""Generated from Smithy shape ``com.amazonaws.rekognition#ProjectDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.customization_feature
    import capo_rekognition.types.dataset_metadata_list
    import capo_rekognition.types.date_time
    import capo_rekognition.types.project_arn
    import capo_rekognition.types.project_auto_update
    import capo_rekognition.types.project_status


class ProjectDescription(TypedDict, closed=True):
    project_arn: NotRequired["capo_rekognition.types.project_arn.ProjectArn"]
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    creation_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The Unix timestamp for the date and time that the project was created.</p>"""
    status: NotRequired["capo_rekognition.types.project_status.ProjectStatus"]
    """<p>The current status of the project.</p>"""
    datasets: NotRequired[
        "capo_rekognition.types.dataset_metadata_list.DatasetMetadataList"
    ]
    """<p> Information about the training and test datasets in the project. </p>"""
    feature: NotRequired[
        "capo_rekognition.types.customization_feature.CustomizationFeature"
    ]
    """<p>Specifies the project that is being customized.</p>"""
    auto_update: NotRequired[
        "capo_rekognition.types.project_auto_update.ProjectAutoUpdate"
    ]
    """<p>Indicates whether automatic retraining will be attempted for the versions of the project. Applies only to adapters. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProjectDescription:
    out: ProjectDescription = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    if data.get("CreationTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["creation_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("Status") is not None:
        import capo_rekognition.types.project_status

        out["status"] = capo_rekognition.types.project_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Datasets") is not None:
        import capo_rekognition.types.dataset_metadata_list

        out["datasets"] = (
            capo_rekognition.types.dataset_metadata_list._deserialize_aws_json_1_1(
                data["Datasets"]
            )
        )
    if data.get("Feature") is not None:
        import capo_rekognition.types.customization_feature

        out["feature"] = (
            capo_rekognition.types.customization_feature._deserialize_aws_json_1_1(
                data["Feature"]
            )
        )
    if data.get("AutoUpdate") is not None:
        import capo_rekognition.types.project_auto_update

        out["auto_update"] = (
            capo_rekognition.types.project_auto_update._deserialize_aws_json_1_1(
                data["AutoUpdate"]
            )
        )
    return out
