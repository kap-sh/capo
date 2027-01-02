"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AmazonPayEnvironmentType``."""

from typing import Literal, TypeAlias, cast

"""Amazon Pay API environment. LIVE for production (pay-api.amazon.com) and SANDBOX for test (pay-api.amazon.com/sandbox). The mode is not encoded in the delegated token, so the merchant declares it."""
AmazonPayEnvironmentType: TypeAlias = Literal[
    "LIVE",
    "SANDBOX",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AmazonPayEnvironmentType) -> str:
    return value


def _deserialize_json(data: str) -> AmazonPayEnvironmentType:
    return cast(AmazonPayEnvironmentType, data)
