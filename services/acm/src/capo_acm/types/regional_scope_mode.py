"""Generated from Smithy shape ``com.amazonaws.acm#RegionalScopeMode``."""

from typing import Literal, TypeAlias, cast

"""How the Regions list is applied. Values can be added; clients must accept values they do not know."""
RegionalScopeMode: TypeAlias = Literal[
    "ALL_REGIONS",
    "INCLUDE",
    "EXCLUDE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegionalScopeMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RegionalScopeMode:
    return cast(RegionalScopeMode, data)
