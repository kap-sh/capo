"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetMetadataForOracledbDatabase``."""

from typing_extensions import NotRequired, TypedDict


class ResourceTargetMetadataForOracledbDatabase(TypedDict, closed=True):
    database_name: NotRequired["str"]
    """The name of the database."""
    database_identifier: NotRequired["str"]
    """The identifier of the database."""
    logical_size_in_bytes: NotRequired["int"]
    """The logical size of the database, in bytes."""
    software_version: NotRequired["str"]
    """The software version of the Oracle database."""
    transparent_data_encryption_enabled: NotRequired["bool"]
    """Specifies whether transparent data encryption is enabled for the database."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceTargetMetadataForOracledbDatabase:
    out: ResourceTargetMetadataForOracledbDatabase = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("DatabaseIdentifier") is not None:
        out["database_identifier"] = data["DatabaseIdentifier"]
    if data.get("LogicalSizeInBytes") is not None:
        out["logical_size_in_bytes"] = data["LogicalSizeInBytes"]
    if data.get("SoftwareVersion") is not None:
        out["software_version"] = data["SoftwareVersion"]
    if data.get("TransparentDataEncryptionEnabled") is not None:
        out["transparent_data_encryption_enabled"] = data[
            "TransparentDataEncryptionEnabled"
        ]
    return out
