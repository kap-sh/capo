"""Generated from Smithy shape ``com.amazonaws.vpclattice#ResourceConfigurationType``."""

from typing import Literal, TypeAlias, cast

ResourceConfigurationType: TypeAlias = Literal[
    "GROUP",
    "CHILD",
    "SINGLE",
    "ARN",
    "CIDR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceConfigurationType) -> str:
    return value


def _deserialize_json(data: str) -> ResourceConfigurationType:
    return cast(ResourceConfigurationType, data)
