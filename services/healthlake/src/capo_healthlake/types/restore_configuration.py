"""Generated from Smithy shape ``com.amazonaws.healthlake#RestoreConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_healthlake.errors import SerializationError
from capo_healthlake.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_healthlake.types.continuous_backup_restore_configuration


class RestoreConfigurationContinuousBackupRestoreConfigurationMember(
    TypedDict, closed=True
):
    ContinuousBackupRestoreConfiguration: "capo_healthlake.types.continuous_backup_restore_configuration.ContinuousBackupRestoreConfiguration"


RestoreConfiguration: TypeAlias = (
    RestoreConfigurationContinuousBackupRestoreConfigurationMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RestoreConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RestoreConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ContinuousBackupRestoreConfiguration" in value:
        import capo_healthlake.types.continuous_backup_restore_configuration

        return {
            "ContinuousBackupRestoreConfiguration": capo_healthlake.types.continuous_backup_restore_configuration._serialize_aws_json_1_0(
                value["ContinuousBackupRestoreConfiguration"]
            )
        }
    else:
        raise SerializationError("RestoreConfiguration: no variant present")
