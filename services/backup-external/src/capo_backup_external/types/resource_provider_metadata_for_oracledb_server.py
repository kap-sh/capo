"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderMetadataForOracledbServer``."""

from typing_extensions import NotRequired, TypedDict


class ResourceProviderMetadataForOracledbServer(TypedDict, closed=True):
    database_count: NotRequired["int"]
    """The number of databases on the resource provider."""
    os_name: NotRequired["str"]
    """The name of the operating system on the resource provider."""
    software_version: NotRequired["str"]
    """The software version of the Oracle database."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderMetadataForOracledbServer) -> dict:
    out: dict = {}
    if "database_count" in value:
        out["DatabaseCount"] = value["database_count"]
    if "os_name" in value:
        out["OsName"] = value["os_name"]
    if "software_version" in value:
        out["SoftwareVersion"] = value["software_version"]
    return out


def deserialize_json(data: dict) -> ResourceProviderMetadataForOracledbServer:
    out: ResourceProviderMetadataForOracledbServer = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseCount") is not None:
        out["database_count"] = data["DatabaseCount"]
    if data.get("OsName") is not None:
        out["os_name"] = data["OsName"]
    if data.get("SoftwareVersion") is not None:
        out["software_version"] = data["SoftwareVersion"]
    return out
