"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_id

BenefitIdentifiers: TypeAlias = list[
    "capo_partnercentral_benefits.types.benefit_id.BenefitId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BenefitIdentifiers) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> BenefitIdentifiers:
    return [item for item in data if item is not None]
