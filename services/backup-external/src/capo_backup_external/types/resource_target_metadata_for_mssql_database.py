"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetMetadataForMssqlDatabase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.mssql_database_recovery_model


class ResourceTargetMetadataForMssqlDatabase(TypedDict, closed=True):
    compatibility_level: NotRequired["str"]
    """The compatibility level of the Microsoft SQL Server database."""
    database_name: NotRequired["str"]
    """The name of the database."""
    database_identifier: NotRequired["str"]
    """The identifier of the database."""
    filestream_status: NotRequired["str"]
    """The FILESTREAM status of the Microsoft SQL Server database."""
    instance_name: NotRequired["str"]
    """The name of the Microsoft SQL Server instance that contains the database."""
    is_system_db: NotRequired["bool"]
    """Specifies whether the database is a system database."""
    logical_size_in_bytes: NotRequired["int"]
    """The logical size of the database, in bytes."""
    recovery_model: NotRequired[
        "capo_backup_external.types.mssql_database_recovery_model.MssqlDatabaseRecoveryModel"
    ]
    """The recovery model of the Microsoft SQL Server database."""
    software_version: NotRequired["str"]
    """The software version of Microsoft SQL Server."""
    transparent_data_encryption_enabled: NotRequired["bool"]
    """Specifies whether transparent data encryption is enabled for the database."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceTargetMetadataForMssqlDatabase) -> dict:
    out: dict = {}
    if "compatibility_level" in value:
        out["CompatibilityLevel"] = value["compatibility_level"]
    if "database_name" in value:
        out["DatabaseName"] = value["database_name"]
    if "database_identifier" in value:
        out["DatabaseIdentifier"] = value["database_identifier"]
    if "filestream_status" in value:
        out["FilestreamStatus"] = value["filestream_status"]
    if "instance_name" in value:
        out["InstanceName"] = value["instance_name"]
    if "is_system_db" in value:
        out["IsSystemDb"] = value["is_system_db"]
    if "logical_size_in_bytes" in value:
        out["LogicalSizeInBytes"] = value["logical_size_in_bytes"]
    if "recovery_model" in value:
        import capo_backup_external.types.mssql_database_recovery_model

        out["RecoveryModel"] = (
            capo_backup_external.types.mssql_database_recovery_model.serialize_json(
                value["recovery_model"]
            )
        )
    if "software_version" in value:
        out["SoftwareVersion"] = value["software_version"]
    if "transparent_data_encryption_enabled" in value:
        out["TransparentDataEncryptionEnabled"] = value[
            "transparent_data_encryption_enabled"
        ]
    return out


def deserialize_json(data: dict) -> ResourceTargetMetadataForMssqlDatabase:
    out: ResourceTargetMetadataForMssqlDatabase = {}  # type: ignore[typeddict-item]
    if data.get("CompatibilityLevel") is not None:
        out["compatibility_level"] = data["CompatibilityLevel"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("DatabaseIdentifier") is not None:
        out["database_identifier"] = data["DatabaseIdentifier"]
    if data.get("FilestreamStatus") is not None:
        out["filestream_status"] = data["FilestreamStatus"]
    if data.get("InstanceName") is not None:
        out["instance_name"] = data["InstanceName"]
    if data.get("IsSystemDb") is not None:
        out["is_system_db"] = data["IsSystemDb"]
    if data.get("LogicalSizeInBytes") is not None:
        out["logical_size_in_bytes"] = data["LogicalSizeInBytes"]
    if data.get("RecoveryModel") is not None:
        import capo_backup_external.types.mssql_database_recovery_model

        out["recovery_model"] = (
            capo_backup_external.types.mssql_database_recovery_model.deserialize_json(
                data["RecoveryModel"]
            )
        )
    if data.get("SoftwareVersion") is not None:
        out["software_version"] = data["SoftwareVersion"]
    if data.get("TransparentDataEncryptionEnabled") is not None:
        out["transparent_data_encryption_enabled"] = data[
            "TransparentDataEncryptionEnabled"
        ]
    return out
