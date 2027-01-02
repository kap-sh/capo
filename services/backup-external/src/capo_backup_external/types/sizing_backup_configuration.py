"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingBackupConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_backup_external.errors import SerializationError
from capo_backup_external.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_database_backup_configuration
    import capo_backup_external.types.sizing_nas_backup_configuration
    import capo_backup_external.types.sizing_standard_backup_configuration


class SizingBackupConfigurationVmwareVmMember(TypedDict, closed=True):
    VmwareVm: "capo_backup_external.types.sizing_standard_backup_configuration.SizingStandardBackupConfiguration"


class SizingBackupConfigurationMssqlDatabaseMember(TypedDict, closed=True):
    MssqlDatabase: "capo_backup_external.types.sizing_database_backup_configuration.SizingDatabaseBackupConfiguration"


class SizingBackupConfigurationOracleDatabaseMember(TypedDict, closed=True):
    OracleDatabase: "capo_backup_external.types.sizing_database_backup_configuration.SizingDatabaseBackupConfiguration"


class SizingBackupConfigurationNasMember(TypedDict, closed=True):
    Nas: "capo_backup_external.types.sizing_nas_backup_configuration.SizingNasBackupConfiguration"


class SizingBackupConfigurationPhysicalServerMember(TypedDict, closed=True):
    PhysicalServer: "capo_backup_external.types.sizing_standard_backup_configuration.SizingStandardBackupConfiguration"


SizingBackupConfiguration: TypeAlias = (
    SizingBackupConfigurationVmwareVmMember
    | SizingBackupConfigurationMssqlDatabaseMember
    | SizingBackupConfigurationOracleDatabaseMember
    | SizingBackupConfigurationNasMember
    | SizingBackupConfigurationPhysicalServerMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SizingBackupConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SizingBackupConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "VmwareVm" in value:
        import capo_backup_external.types.sizing_standard_backup_configuration

        return {
            "VmwareVm": capo_backup_external.types.sizing_standard_backup_configuration._serialize_json(
                value["VmwareVm"]
            )
        }
    elif "MssqlDatabase" in value:
        import capo_backup_external.types.sizing_database_backup_configuration

        return {
            "MssqlDatabase": capo_backup_external.types.sizing_database_backup_configuration._serialize_json(
                value["MssqlDatabase"]
            )
        }
    elif "OracleDatabase" in value:
        import capo_backup_external.types.sizing_database_backup_configuration

        return {
            "OracleDatabase": capo_backup_external.types.sizing_database_backup_configuration._serialize_json(
                value["OracleDatabase"]
            )
        }
    elif "Nas" in value:
        import capo_backup_external.types.sizing_nas_backup_configuration

        return {
            "Nas": capo_backup_external.types.sizing_nas_backup_configuration._serialize_json(
                value["Nas"]
            )
        }
    elif "PhysicalServer" in value:
        import capo_backup_external.types.sizing_standard_backup_configuration

        return {
            "PhysicalServer": capo_backup_external.types.sizing_standard_backup_configuration._serialize_json(
                value["PhysicalServer"]
            )
        }
    else:
        raise SerializationError("SizingBackupConfiguration: no variant present")
