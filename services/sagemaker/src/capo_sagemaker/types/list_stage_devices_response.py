"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListStageDevicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.device_deployment_summaries
    import capo_sagemaker.types.next_token


class ListStageDevicesResponse(TypedDict, closed=True):
    device_deployment_summaries: NotRequired[
        "capo_sagemaker.types.device_deployment_summaries.DeviceDeploymentSummaries"
    ]
    """<p>List of summaries of devices allocated to the stage.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The token to use when calling the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListStageDevicesResponse:
    out: ListStageDevicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceDeploymentSummaries") is not None:
        import capo_sagemaker.types.device_deployment_summaries

        out["device_deployment_summaries"] = (
            capo_sagemaker.types.device_deployment_summaries._deserialize_aws_json_1_1(
                data["DeviceDeploymentSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
