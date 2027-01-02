"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#Statuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_application_status

Statuses: TypeAlias = list[
    "capo_partnercentral_benefits.types.benefit_application_status.BenefitApplicationStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Statuses) -> list:
    import capo_partnercentral_benefits.types.benefit_application_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.benefit_application_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
