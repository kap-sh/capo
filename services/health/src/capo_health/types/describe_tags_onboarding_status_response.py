"""Generated from Smithy shape ``com.amazonaws.health#DescribeTagsOnboardingStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.tags_onboarding_status


class DescribeTagsOnboardingStatusResponse(TypedDict, closed=True):
    status: NotRequired["capo_health.types.tags_onboarding_status.TagsOnboardingStatus"]
    """<p>The current onboarding status of the tags feature for the account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTagsOnboardingStatusResponse:
    out: DescribeTagsOnboardingStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_health.types.tags_onboarding_status

        out["status"] = (
            capo_health.types.tags_onboarding_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeTagsOnboardingStatusResponse:
    out: DescribeTagsOnboardingStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_health.types.tags_onboarding_status

        out["status"] = capo_health.types.tags_onboarding_status._deserialize_cbor(
            data["status"]
        )
    return out
