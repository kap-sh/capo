"""Generated from Smithy shape ``com.amazonaws.acm#InventoryKeyAlgorithm``."""

from typing import Literal, TypeAlias, cast

"""The algorithm of a certificate's public key. Values can be added; clients must accept values they do not know."""
InventoryKeyAlgorithm: TypeAlias = Literal[
    "RSA_1024",
    "RSA_2048",
    "RSA_3072",
    "RSA_4096",
    "EC_prime256v1",
    "EC_secp384r1",
    "EC_secp521r1",
    "ED25519",
    "ED448",
    "OTHER",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryKeyAlgorithm) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InventoryKeyAlgorithm:
    return cast(InventoryKeyAlgorithm, data)
