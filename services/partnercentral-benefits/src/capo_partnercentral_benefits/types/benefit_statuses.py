"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_status

BenefitStatuses: TypeAlias = list[
    "capo_partnercentral_benefits.types.benefit_status.BenefitStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BenefitStatuses) -> list:
    import capo_partnercentral_benefits.types.benefit_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.benefit_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
