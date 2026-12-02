"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderMetadataForMssqlServer``."""

from typing_extensions import NotRequired, TypedDict


class ResourceProviderMetadataForMssqlServer(TypedDict, closed=True):
    database_count: NotRequired["int"]
    """The number of databases on the resource provider."""
    instance_count: NotRequired["int"]
    """The number of Microsoft SQL Server instances on the resource provider."""
    os_name: NotRequired["str"]
    """The name of the operating system on the resource provider."""
    os_type: NotRequired["str"]
    """The type of operating system on the resource provider."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceProviderMetadataForMssqlServer) -> dict:
    out: dict = {}
    if "database_count" in value:
        out["DatabaseCount"] = value["database_count"]
    if "instance_count" in value:
        out["InstanceCount"] = value["instance_count"]
    if "os_name" in value:
        out["OsName"] = value["os_name"]
    if "os_type" in value:
        out["OsType"] = value["os_type"]
    return out


def deserialize_json(data: dict) -> ResourceProviderMetadataForMssqlServer:
    out: ResourceProviderMetadataForMssqlServer = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseCount") is not None:
        out["database_count"] = data["DatabaseCount"]
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    if data.get("OsName") is not None:
        out["os_name"] = data["OsName"]
    if data.get("OsType") is not None:
        out["os_type"] = data["OsType"]
    return out
