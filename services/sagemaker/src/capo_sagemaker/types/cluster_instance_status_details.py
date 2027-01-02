"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstanceStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_instance_status


class ClusterInstanceStatusDetails(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.cluster_instance_status.ClusterInstanceStatus"
    ]
    """<p>The status of an instance in a SageMaker HyperPod cluster.</p>"""
    message: NotRequired["str"]
    """<p>The message from an instance in a SageMaker HyperPod cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterInstanceStatusDetails:
    out: ClusterInstanceStatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.cluster_instance_status

        out["status"] = (
            capo_sagemaker.types.cluster_instance_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
