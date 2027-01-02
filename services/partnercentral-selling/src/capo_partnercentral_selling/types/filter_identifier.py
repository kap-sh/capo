"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterIdentifier``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_identifier

FilterIdentifier: TypeAlias = list[
    "capo_partnercentral_selling.types.opportunity_identifier.OpportunityIdentifier"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterIdentifier) -> list:
    return list(value)
