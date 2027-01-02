"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DataProviderDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class DataProviderDescriptor(TypedDict, closed=True):
    secrets_manager_secret_id: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The identifier of the Amazon Web Services Secrets Manager Secret used to store access credentials for the data provider.</p>"""
    secrets_manager_access_role_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The ARN of the role used to access Amazon Web Services Secrets Manager.</p>"""
    data_provider_name: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The user-friendly name of the data provider.</p>"""
    data_provider_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the data provider.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataProviderDescriptor:
    out: DataProviderDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("SecretsManagerSecretId") is not None:
        out["secrets_manager_secret_id"] = data["SecretsManagerSecretId"]
    if data.get("SecretsManagerAccessRoleArn") is not None:
        out["secrets_manager_access_role_arn"] = data["SecretsManagerAccessRoleArn"]
    if data.get("DataProviderName") is not None:
        out["data_provider_name"] = data["DataProviderName"]
    if data.get("DataProviderArn") is not None:
        out["data_provider_arn"] = data["DataProviderArn"]
    return out
