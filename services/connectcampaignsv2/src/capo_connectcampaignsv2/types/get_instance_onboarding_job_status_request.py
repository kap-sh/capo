"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#GetInstanceOnboardingJobStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_id


class GetInstanceOnboardingJobStatusRequest(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"


# --- restJson1 ser/de ---
def serialize_json(value: GetInstanceOnboardingJobStatusRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetInstanceOnboardingJobStatusRequest:
    out: GetInstanceOnboardingJobStatusRequest = {}  # type: ignore[typeddict-item]
    if data.get("connectInstanceId") is not None:
        out["connect_instance_id"] = data["connectInstanceId"]
    else:
        out["connect_instance_id"] = ""
    return out
