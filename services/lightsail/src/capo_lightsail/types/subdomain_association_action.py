"""Generated from Smithy shape ``com.amazonaws.lightsail#SubdomainAssociationAction``."""

from typing import Literal, TypeAlias

SubdomainAssociationAction: TypeAlias = Literal[
    "ASSOCIATE",
    "DISASSOCIATE",
    "TRANSFER",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubdomainAssociationAction) -> str:
    return value
