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
def serialize_json(value: ResourceTargetMetadataForOracledbDatabase) -> dict:
    out: dict = {}
    if "database_name" in value:
        out["DatabaseName"] = value["database_name"]
    if "database_identifier" in value:
        out["DatabaseIdentifier"] = value["database_identifier"]
    if "logical_size_in_bytes" in value:
        out["LogicalSizeInBytes"] = value["logical_size_in_bytes"]
    if "software_version" in value:
        out["SoftwareVersion"] = value["software_version"]
    if "transparent_data_encryption_enabled" in value:
        out["TransparentDataEncryptionEnabled"] = value[
            "transparent_data_encryption_enabled"
        ]
    return out


def deserialize_json(data: dict) -> ResourceTargetMetadataForOracledbDatabase:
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
