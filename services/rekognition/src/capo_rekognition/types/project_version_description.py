"""Generated from Smithy shape ``com.amazonaws.rekognition#ProjectVersionDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.customization_feature
    import capo_rekognition.types.customization_feature_config
    import capo_rekognition.types.date_time
    import capo_rekognition.types.evaluation_result
    import capo_rekognition.types.ground_truth_manifest
    import capo_rekognition.types.inference_units
    import capo_rekognition.types.kms_key_id
    import capo_rekognition.types.output_config
    import capo_rekognition.types.project_version_arn
    import capo_rekognition.types.project_version_status
    import capo_rekognition.types.status_message
    import capo_rekognition.types.string
    import capo_rekognition.types.testing_data_result
    import capo_rekognition.types.training_data_result
    import capo_rekognition.types.u_long
    import capo_rekognition.types.version_description


class ProjectVersionDescription(TypedDict, closed=True):
    project_version_arn: NotRequired[
        "capo_rekognition.types.project_version_arn.ProjectVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the project version. </p>"""
    creation_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The Unix datetime for the date and time that training started.</p>"""
    min_inference_units: NotRequired[
        "capo_rekognition.types.inference_units.InferenceUnits"
    ]
    """<p>The minimum number of inference units used by the model. Applies only to Custom Labels projects. For more information, see <a>StartProjectVersion</a>.</p>"""
    status: NotRequired[
        "capo_rekognition.types.project_version_status.ProjectVersionStatus"
    ]
    """<p>The current status of the model version.</p>"""
    status_message: NotRequired["capo_rekognition.types.status_message.StatusMessage"]
    """<p>A descriptive message for an error or warning that occurred.</p>"""
    billable_training_time_in_seconds: NotRequired[
        "capo_rekognition.types.u_long.ULong"
    ]
    """<p>The duration, in seconds, that you were billed for a successful training of the model version. This value is only returned if the model version has been successfully trained.</p>"""
    training_end_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The Unix date and time that training of the model ended.</p>"""
    output_config: NotRequired["capo_rekognition.types.output_config.OutputConfig"]
    """<p>The location where training results are saved.</p>"""
    training_data_result: NotRequired[
        "capo_rekognition.types.training_data_result.TrainingDataResult"
    ]
    """<p>Contains information about the training results.</p>"""
    testing_data_result: NotRequired[
        "capo_rekognition.types.testing_data_result.TestingDataResult"
    ]
    """<p>Contains information about the testing results.</p>"""
    evaluation_result: NotRequired[
        "capo_rekognition.types.evaluation_result.EvaluationResult"
    ]
    """<p>The training results. <code>EvaluationResult</code> is only returned if training is successful.</p>"""
    manifest_summary: NotRequired[
        "capo_rekognition.types.ground_truth_manifest.GroundTruthManifest"
    ]
    """<p>The location of the summary manifest. The summary manifest provides aggregate data validation results for the training and test datasets.</p>"""
    kms_key_id: NotRequired["capo_rekognition.types.kms_key_id.KmsKeyId"]
    """<p>The identifer for the AWS Key Management Service key (AWS KMS key) that was used to encrypt the model during training. </p>"""
    max_inference_units: NotRequired[
        "capo_rekognition.types.inference_units.InferenceUnits"
    ]
    """<p>The maximum number of inference units Amazon Rekognition uses to auto-scale the model. Applies only to Custom Labels projects. For more information, see <a>StartProjectVersion</a>.</p>"""
    source_project_version_arn: NotRequired[
        "capo_rekognition.types.project_version_arn.ProjectVersionArn"
    ]
    """<p>If the model version was copied from a different project, <code>SourceProjectVersionArn</code> contains the ARN of the source model version. </p>"""
    version_description: NotRequired[
        "capo_rekognition.types.version_description.VersionDescription"
    ]
    """<p>A user-provided description of the project version.</p>"""
    feature: NotRequired[
        "capo_rekognition.types.customization_feature.CustomizationFeature"
    ]
    """<p>The feature that was customized.</p>"""
    base_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>The base detection model version used to create the project version.</p>"""
    feature_config: NotRequired[
        "capo_rekognition.types.customization_feature_config.CustomizationFeatureConfig"
    ]
    """<p>Feature specific configuration that was applied during training.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProjectVersionDescription:
    out: ProjectVersionDescription = {}  # type: ignore[typeddict-item]
    if data.get("ProjectVersionArn") is not None:
        out["project_version_arn"] = data["ProjectVersionArn"]
    if data.get("CreationTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["creation_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("MinInferenceUnits") is not None:
        out["min_inference_units"] = data["MinInferenceUnits"]
    if data.get("Status") is not None:
        import capo_rekognition.types.project_version_status

        out["status"] = (
            capo_rekognition.types.project_version_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("BillableTrainingTimeInSeconds") is not None:
        out["billable_training_time_in_seconds"] = data["BillableTrainingTimeInSeconds"]
    if data.get("TrainingEndTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["training_end_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["TrainingEndTimestamp"]
            )
        )
    if data.get("OutputConfig") is not None:
        import capo_rekognition.types.output_config

        out["output_config"] = (
            capo_rekognition.types.output_config._deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("TrainingDataResult") is not None:
        import capo_rekognition.types.training_data_result

        out["training_data_result"] = (
            capo_rekognition.types.training_data_result._deserialize_aws_json_1_1(
                data["TrainingDataResult"]
            )
        )
    if data.get("TestingDataResult") is not None:
        import capo_rekognition.types.testing_data_result

        out["testing_data_result"] = (
            capo_rekognition.types.testing_data_result._deserialize_aws_json_1_1(
                data["TestingDataResult"]
            )
        )
    if data.get("EvaluationResult") is not None:
        import capo_rekognition.types.evaluation_result

        out["evaluation_result"] = (
            capo_rekognition.types.evaluation_result._deserialize_aws_json_1_1(
                data["EvaluationResult"]
            )
        )
    if data.get("ManifestSummary") is not None:
        import capo_rekognition.types.ground_truth_manifest

        out["manifest_summary"] = (
            capo_rekognition.types.ground_truth_manifest._deserialize_aws_json_1_1(
                data["ManifestSummary"]
            )
        )
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("MaxInferenceUnits") is not None:
        out["max_inference_units"] = data["MaxInferenceUnits"]
    if data.get("SourceProjectVersionArn") is not None:
        out["source_project_version_arn"] = data["SourceProjectVersionArn"]
    if data.get("VersionDescription") is not None:
        out["version_description"] = data["VersionDescription"]
    if data.get("Feature") is not None:
        import capo_rekognition.types.customization_feature

        out["feature"] = (
            capo_rekognition.types.customization_feature._deserialize_aws_json_1_1(
                data["Feature"]
            )
        )
    if data.get("BaseModelVersion") is not None:
        out["base_model_version"] = data["BaseModelVersion"]
    if data.get("FeatureConfig") is not None:
        import capo_rekognition.types.customization_feature_config

        out["feature_config"] = (
            capo_rekognition.types.customization_feature_config._deserialize_aws_json_1_1(
                data["FeatureConfig"]
            )
        )
    return out
