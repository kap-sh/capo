"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#RelationshipIdentifierFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.relationship_identifier

RelationshipIdentifierFilterList: TypeAlias = list[
    "capo_partnercentral_channel.types.relationship_identifier.RelationshipIdentifier"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RelationshipIdentifierFilterList) -> list:
    return list(value)
