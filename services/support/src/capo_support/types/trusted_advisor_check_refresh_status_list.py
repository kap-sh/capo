"""Generated from Smithy shape ``com.amazonaws.support#TrustedAdvisorCheckRefreshStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.trusted_advisor_check_refresh_status

TrustedAdvisorCheckRefreshStatusList: TypeAlias = list[
    "capo_support.types.trusted_advisor_check_refresh_status.TrustedAdvisorCheckRefreshStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrustedAdvisorCheckRefreshStatusList:
    import capo_support.types.trusted_advisor_check_refresh_status

    out: TrustedAdvisorCheckRefreshStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support.types.trusted_advisor_check_refresh_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
