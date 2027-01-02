"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#GetInstanceOnboardingJobStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_onboarding_job_status


class GetInstanceOnboardingJobStatusResponse(TypedDict, closed=True):
    connect_instance_onboarding_job_status: NotRequired[
        "capo_connectcampaignsv2.types.instance_onboarding_job_status.InstanceOnboardingJobStatus"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInstanceOnboardingJobStatusResponse:
    out: GetInstanceOnboardingJobStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectInstanceOnboardingJobStatus") is not None:
        import capo_connectcampaignsv2.types.instance_onboarding_job_status

        out["connect_instance_onboarding_job_status"] = (
            capo_connectcampaignsv2.types.instance_onboarding_job_status._deserialize_json(
                data["connectInstanceOnboardingJobStatus"]
            )
        )
    return out
