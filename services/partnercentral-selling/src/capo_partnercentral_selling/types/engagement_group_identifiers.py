"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementGroupIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_group_arn_or_identifier

EngagementGroupIdentifiers: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_group_arn_or_identifier.EngagementGroupArnOrIdentifier"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementGroupIdentifiers) -> list:
    return list(value)
