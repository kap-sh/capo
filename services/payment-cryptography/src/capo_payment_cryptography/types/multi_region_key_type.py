"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#MultiRegionKeyType``."""

from typing import Literal, TypeAlias, cast

"""Defines the replication type of a key"""
MultiRegionKeyType: TypeAlias = Literal[
    "PRIMARY",
    "REPLICA",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> MultiRegionKeyType:
    return cast(MultiRegionKeyType, data)
