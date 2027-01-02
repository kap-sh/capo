"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#WAFConfigDataType``."""

from typing import Literal, TypeAlias

WAFConfigDataType: TypeAlias = Literal[
    "DefaultAction",
    "VisibilityConfig",
    "CaptchaConfig",
    "ChallengeConfig",
    "CustomResponseBodies",
    "LoggingConfiguration",
    "DataProtectionConfig",
    "AssociationConfig",
    "OnSourceDDoSProtectionConfig",
    "TokenDomains",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WAFConfigDataType) -> str:
    return value
