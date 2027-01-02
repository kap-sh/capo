"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLCandidate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_container_definitions
    import capo_sagemaker.types.auto_ml_failure_reason
    import capo_sagemaker.types.auto_ml_inference_container_definitions
    import capo_sagemaker.types.candidate_name
    import capo_sagemaker.types.candidate_properties
    import capo_sagemaker.types.candidate_status
    import capo_sagemaker.types.candidate_steps
    import capo_sagemaker.types.final_auto_ml_job_objective_metric
    import capo_sagemaker.types.objective_status
    import capo_sagemaker.types.timestamp


class AutoMLCandidate(TypedDict, closed=True):
    candidate_name: NotRequired["capo_sagemaker.types.candidate_name.CandidateName"]
    """<p>The name of the candidate.</p>"""
    final_auto_ml_job_objective_metric: NotRequired[
        "capo_sagemaker.types.final_auto_ml_job_objective_metric.FinalAutoMLJobObjectiveMetric"
    ]
    objective_status: NotRequired[
        "capo_sagemaker.types.objective_status.ObjectiveStatus"
    ]
    """<p>The objective's status.</p>"""
    candidate_steps: NotRequired["capo_sagemaker.types.candidate_steps.CandidateSteps"]
    """<p>Information about the candidate's steps.</p>"""
    candidate_status: NotRequired[
        "capo_sagemaker.types.candidate_status.CandidateStatus"
    ]
    """<p>The candidate's status.</p>"""
    inference_containers: NotRequired[
        "capo_sagemaker.types.auto_ml_container_definitions.AutoMLContainerDefinitions"
    ]
    """<p>Information about the recommended inference container definitions.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The creation time.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The end time.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The last modified time.</p>"""
    failure_reason: NotRequired[
        "capo_sagemaker.types.auto_ml_failure_reason.AutoMLFailureReason"
    ]
    """<p>The failure reason.</p>"""
    candidate_properties: NotRequired[
        "capo_sagemaker.types.candidate_properties.CandidateProperties"
    ]
    """<p>The properties of an AutoML candidate job.</p>"""
    inference_container_definitions: NotRequired[
        "capo_sagemaker.types.auto_ml_inference_container_definitions.AutoMLInferenceContainerDefinitions"
    ]
    """<p>The mapping of all supported processing unit (CPU, GPU, etc...) to inference container definitions for the candidate. This field is populated for the AutoML jobs V2 (for example, for jobs created by calling <code>CreateAutoMLJobV2</code>) related to image or text classification problem types only.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLCandidate:
    out: AutoMLCandidate = {}  # type: ignore[typeddict-item]
    if data.get("CandidateName") is not None:
        out["candidate_name"] = data["CandidateName"]
    if data.get("FinalAutoMLJobObjectiveMetric") is not None:
        import capo_sagemaker.types.final_auto_ml_job_objective_metric

        out["final_auto_ml_job_objective_metric"] = (
            capo_sagemaker.types.final_auto_ml_job_objective_metric._deserialize_aws_json_1_1(
                data["FinalAutoMLJobObjectiveMetric"]
            )
        )
    if data.get("ObjectiveStatus") is not None:
        import capo_sagemaker.types.objective_status

        out["objective_status"] = (
            capo_sagemaker.types.objective_status._deserialize_aws_json_1_1(
                data["ObjectiveStatus"]
            )
        )
    if data.get("CandidateSteps") is not None:
        import capo_sagemaker.types.candidate_steps

        out["candidate_steps"] = (
            capo_sagemaker.types.candidate_steps._deserialize_aws_json_1_1(
                data["CandidateSteps"]
            )
        )
    if data.get("CandidateStatus") is not None:
        import capo_sagemaker.types.candidate_status

        out["candidate_status"] = (
            capo_sagemaker.types.candidate_status._deserialize_aws_json_1_1(
                data["CandidateStatus"]
            )
        )
    if data.get("InferenceContainers") is not None:
        import capo_sagemaker.types.auto_ml_container_definitions

        out["inference_containers"] = (
            capo_sagemaker.types.auto_ml_container_definitions._deserialize_aws_json_1_1(
                data["InferenceContainers"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("CandidateProperties") is not None:
        import capo_sagemaker.types.candidate_properties

        out["candidate_properties"] = (
            capo_sagemaker.types.candidate_properties._deserialize_aws_json_1_1(
                data["CandidateProperties"]
            )
        )
    if data.get("InferenceContainerDefinitions") is not None:
        import capo_sagemaker.types.auto_ml_inference_container_definitions

        out["inference_container_definitions"] = (
            capo_sagemaker.types.auto_ml_inference_container_definitions._deserialize_aws_json_1_1(
                data["InferenceContainerDefinitions"]
            )
        )
    return out
