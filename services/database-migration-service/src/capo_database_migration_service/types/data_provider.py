"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DataProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.data_provider_settings
    import capo_database_migration_service.types.iso8601_date_time
    import capo_database_migration_service.types.string


class DataProvider(TypedDict, closed=True):
    data_provider_name: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The name of the data provider.</p>"""
    data_provider_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) string that uniquely identifies the data provider.</p>"""
    data_provider_creation_time: NotRequired[
        "capo_database_migration_service.types.iso8601_date_time.Iso8601DateTime"
    ]
    """<p>The time the data provider was created.</p>"""
    description: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>A description of the data provider. Descriptions can have up to 31 characters. A description can contain only ASCII letters, digits, and hyphens ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only begin with a letter.</p>"""
    engine: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The type of database engine for the data provider.</p> <p>Valid values: <code>aurora</code>, <code>aurora-postgresql</code>, <code>db2</code>, <code>db2-zos</code>, <code>docdb</code>, <code>mariadb</code>, <code>mongodb</code>, <code>mysql</code>, <code>oracle</code>, <code>postgres</code>, <code>redshift</code>, <code>sqlserver</code>, and <code>sybase</code>. A value of <code>aurora</code> represents Amazon Aurora MySQL-Compatible Edition.</p>"""
    virtual: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether the data provider is virtual.</p>"""
    settings: NotRequired[
        "capo_database_migration_service.types.data_provider_settings.DataProviderSettings"
    ]
    """<p>The settings in JSON format for a data provider.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataProvider:
    out: DataProvider = {}  # type: ignore[typeddict-item]
    if data.get("DataProviderName") is not None:
        out["data_provider_name"] = data["DataProviderName"]
    if data.get("DataProviderArn") is not None:
        out["data_provider_arn"] = data["DataProviderArn"]
    if data.get("DataProviderCreationTime") is not None:
        import capo_database_migration_service.types.iso8601_date_time

        out["data_provider_creation_time"] = (
            capo_database_migration_service.types.iso8601_date_time._deserialize_aws_json_1_1(
                data["DataProviderCreationTime"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Engine") is not None:
        out["engine"] = data["Engine"]
    if data.get("Virtual") is not None:
        out["virtual"] = data["Virtual"]
    if data.get("Settings") is not None:
        import capo_database_migration_service.types.data_provider_settings

        out["settings"] = (
            capo_database_migration_service.types.data_provider_settings._deserialize_aws_json_1_1(
                data["Settings"]
            )
        )
    return out
