"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitAllocationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_allocation_status

BenefitAllocationStatusList: TypeAlias = list[
    "capo_partnercentral_benefits.types.benefit_allocation_status.BenefitAllocationStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BenefitAllocationStatusList) -> list:
    import capo_partnercentral_benefits.types.benefit_allocation_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.benefit_allocation_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
