"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaKeyStorageSecurityStandard``."""

from typing import Literal, TypeAlias, cast

"""How a certificate authority's private key is stored. For what each value means, see KeyStorageSecurityStandard in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaKeyStorageSecurityStandard: TypeAlias = Literal[
    "FIPS_140_2_LEVEL_2_OR_HIGHER",
    "FIPS_140_2_LEVEL_3_OR_HIGHER",
    "CCPC_LEVEL_1_OR_HIGHER",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaKeyStorageSecurityStandard) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaKeyStorageSecurityStandard:
    return cast(PrivateCaKeyStorageSecurityStandard, data)
