"""Generated from Smithy shape ``com.amazonaws.codedeploy#BatchGetDeploymentInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.error_message
    import capo_codedeploy.types.instance_summary_list


class BatchGetDeploymentInstancesOutput(TypedDict, closed=True):
    instances_summary: NotRequired[
        "capo_codedeploy.types.instance_summary_list.InstanceSummaryList"
    ]
    """<p>Information about the instance.</p>"""
    error_message: NotRequired["capo_codedeploy.types.error_message.ErrorMessage"]
    """<p>Information about errors that might have occurred during the API call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetDeploymentInstancesOutput:
    out: BatchGetDeploymentInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("instancesSummary") is not None:
        import capo_codedeploy.types.instance_summary_list

        out["instances_summary"] = (
            capo_codedeploy.types.instance_summary_list._deserialize_aws_json_1_1(
                data["instancesSummary"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetDeploymentInstancesOutput:
    out: BatchGetDeploymentInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("instancesSummary") is not None:
        import capo_codedeploy.types.instance_summary_list

        out["instances_summary"] = (
            capo_codedeploy.types.instance_summary_list._deserialize_cbor(
                data["instancesSummary"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
