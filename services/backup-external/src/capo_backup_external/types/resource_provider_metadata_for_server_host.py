"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderMetadataForServerHost``."""

from typing_extensions import NotRequired, TypedDict


class ResourceProviderMetadataForServerHost(TypedDict, closed=True):
    logical_size_in_bytes: NotRequired["int"]
    """The logical size of the server host, in bytes."""
    os_name: NotRequired["str"]
    """The name of the operating system on the resource provider."""
    os_type: NotRequired["str"]
    """The type of operating system on the resource provider."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceProviderMetadataForServerHost:
    out: ResourceProviderMetadataForServerHost = {}  # type: ignore[typeddict-item]
    if data.get("LogicalSizeInBytes") is not None:
        out["logical_size_in_bytes"] = data["LogicalSizeInBytes"]
    if data.get("OsName") is not None:
        out["os_name"] = data["OsName"]
    if data.get("OsType") is not None:
        out["os_type"] = data["OsType"]
    return out
