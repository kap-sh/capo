"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetType``."""

from typing import Literal, TypeAlias, cast

ResourceTargetType: TypeAlias = Literal[
    "MSSQL_DATABASE",
    "NAS_FILESYSTEM",
    "ORACLEDB_DATABASE",
    "SERVER_FILESYSTEM",
    "VMWARE_VM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetType) -> str:
    return value


def _deserialize_json(data: str) -> ResourceTargetType:
    return cast(ResourceTargetType, data)
