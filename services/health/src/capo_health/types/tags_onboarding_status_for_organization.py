"""Generated from Smithy shape ``com.amazonaws.health#TagsOnboardingStatusForOrganization``."""

from typing import Literal, TypeAlias, cast

TagsOnboardingStatusForOrganization: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> TagsOnboardingStatusForOrganization:
    return cast(TagsOnboardingStatusForOrganization, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> TagsOnboardingStatusForOrganization:
    return cast(TagsOnboardingStatusForOrganization, data)
