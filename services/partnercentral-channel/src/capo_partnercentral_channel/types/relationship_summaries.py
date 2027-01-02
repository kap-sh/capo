"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#RelationshipSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.relationship_summary

RelationshipSummaries: TypeAlias = list[
    "capo_partnercentral_channel.types.relationship_summary.RelationshipSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RelationshipSummaries:
    import capo_partnercentral_channel.types.relationship_summary

    out: RelationshipSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_channel.types.relationship_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
