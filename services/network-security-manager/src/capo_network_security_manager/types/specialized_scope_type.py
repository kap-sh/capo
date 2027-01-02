"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#SpecializedScopeType``."""

from typing import Literal, TypeAlias, cast

SpecializedScopeType: TypeAlias = Literal["IGW_FIREWALL_SUBNET_CONNECTIVITY_OVERRIDE",]


# --- restJson1 ser/de ---
def _serialize_json(value: SpecializedScopeType) -> str:
    return value


def _deserialize_json(data: str) -> SpecializedScopeType:
    return cast(SpecializedScopeType, data)
