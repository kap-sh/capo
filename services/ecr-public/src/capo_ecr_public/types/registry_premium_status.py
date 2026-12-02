"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RegistryPremiumStatus``."""

from typing import Literal, TypeAlias, cast

RegistryPremiumStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RegistryPremiumStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> RegistryPremiumStatus:
    return cast(RegistryPremiumStatus, data)
