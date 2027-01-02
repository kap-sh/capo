"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceEnvironmentType``."""

from typing import Literal, TypeAlias, cast

ApplianceEnvironmentType: TypeAlias = Literal[
    "EC2",
    "VMWARE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplianceEnvironmentType) -> str:
    return value


def _deserialize_json(data: str) -> ApplianceEnvironmentType:
    return cast(ApplianceEnvironmentType, data)
