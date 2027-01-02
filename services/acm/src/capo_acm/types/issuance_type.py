"""Generated from Smithy shape ``com.amazonaws.acm#IssuanceType``."""

from typing import Literal, TypeAlias, cast

"""How a certificate was issued or brought into AWS. Values can be added; clients must accept values they do not know."""
IssuanceType: TypeAlias = Literal[
    "AMAZON_ISSUED",
    "PRIVATE_CA_ISSUED",
    "IMPORTED",
    "EXTERNAL",
    "PRIVATE_CA_DIRECT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IssuanceType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> IssuanceType:
    return cast(IssuanceType, data)
