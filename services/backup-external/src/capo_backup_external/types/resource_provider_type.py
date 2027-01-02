"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderType``."""

from typing import Literal, TypeAlias, cast

ResourceProviderType: TypeAlias = Literal[
    "MSSQL_SERVER",
    "NAS_SHARE",
    "ORACLEDB_SERVER",
    "ORACLEDB_CLUSTER",
    "SERVER_HOST",
    "VMWARE_ESXI",
    "VMWARE_VCENTER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderType) -> str:
    return value


def _deserialize_json(data: str) -> ResourceProviderType:
    return cast(ResourceProviderType, data)
