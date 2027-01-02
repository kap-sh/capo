"""Generated from Smithy shape ``com.amazonaws.sagemaker#AlgorithmSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.algorithm_arn
    import capo_sagemaker.types.algorithm_status
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.entity_name


class AlgorithmSummary(TypedDict, closed=True):
    algorithm_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the algorithm that is described by the summary.</p>"""
    algorithm_arn: NotRequired["capo_sagemaker.types.algorithm_arn.AlgorithmArn"]
    """<p>The Amazon Resource Name (ARN) of the algorithm.</p>"""
    algorithm_description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>A brief description of the algorithm.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp that shows when the algorithm was created.</p>"""
    algorithm_status: NotRequired[
        "capo_sagemaker.types.algorithm_status.AlgorithmStatus"
    ]
    """<p>The overall status of the algorithm.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AlgorithmSummary:
    out: AlgorithmSummary = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmName") is not None:
        out["algorithm_name"] = data["AlgorithmName"]
    if data.get("AlgorithmArn") is not None:
        out["algorithm_arn"] = data["AlgorithmArn"]
    if data.get("AlgorithmDescription") is not None:
        out["algorithm_description"] = data["AlgorithmDescription"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("AlgorithmStatus") is not None:
        import capo_sagemaker.types.algorithm_status

        out["algorithm_status"] = (
            capo_sagemaker.types.algorithm_status._deserialize_aws_json_1_1(
                data["AlgorithmStatus"]
            )
        )
    return out
