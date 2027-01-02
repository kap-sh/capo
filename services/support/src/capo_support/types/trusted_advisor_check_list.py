"""Generated from Smithy shape ``com.amazonaws.support#TrustedAdvisorCheckList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.trusted_advisor_check_description

TrustedAdvisorCheckList: TypeAlias = list[
    "capo_support.types.trusted_advisor_check_description.TrustedAdvisorCheckDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrustedAdvisorCheckList:
    import capo_support.types.trusted_advisor_check_description

    out: TrustedAdvisorCheckList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support.types.trusted_advisor_check_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
