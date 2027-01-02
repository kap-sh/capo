"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitAllocationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_allocation_summary

BenefitAllocationSummaries: TypeAlias = list[
    "capo_partnercentral_benefits.types.benefit_allocation_summary.BenefitAllocationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BenefitAllocationSummaries:
    import capo_partnercentral_benefits.types.benefit_allocation_summary

    out: BenefitAllocationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_benefits.types.benefit_allocation_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
