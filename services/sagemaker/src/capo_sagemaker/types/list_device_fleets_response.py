"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListDeviceFleetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.device_fleet_summaries
    import capo_sagemaker.types.next_token


class ListDeviceFleetsResponse(TypedDict, closed=True):
    device_fleet_summaries: NotRequired[
        "capo_sagemaker.types.device_fleet_summaries.DeviceFleetSummaries"
    ]
    """<p>Summary of the device fleet.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The response from the last list when returning a list large enough to need tokening.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDeviceFleetsResponse:
    out: ListDeviceFleetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceFleetSummaries") is not None:
        import capo_sagemaker.types.device_fleet_summaries

        out["device_fleet_summaries"] = (
            capo_sagemaker.types.device_fleet_summaries._deserialize_aws_json_1_1(
                data["DeviceFleetSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
