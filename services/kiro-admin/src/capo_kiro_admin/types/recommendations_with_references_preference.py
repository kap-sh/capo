"""Generated from Smithy shape ``com.amazonaws.kiroadmin#RecommendationsWithReferencesPreference``."""

from typing import Literal, TypeAlias

"""Whether Kiro returns code suggestions that match public code."""
RecommendationsWithReferencesPreference: TypeAlias = Literal[
    "BLOCK",
    "ALLOW",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RecommendationsWithReferencesPreference) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RecommendationsWithReferencesPreference) -> str:
    return value
