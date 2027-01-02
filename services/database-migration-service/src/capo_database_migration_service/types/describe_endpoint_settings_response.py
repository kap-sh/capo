"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeEndpointSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.endpoint_settings_list
    import capo_database_migration_service.types.string


class DescribeEndpointSettingsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    endpoint_settings: NotRequired[
        "capo_database_migration_service.types.endpoint_settings_list.EndpointSettingsList"
    ]
    """<p>Descriptions of the endpoint settings available for your source or target database engine.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEndpointSettingsResponse:
    out: DescribeEndpointSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("EndpointSettings") is not None:
        import capo_database_migration_service.types.endpoint_settings_list

        out["endpoint_settings"] = (
            capo_database_migration_service.types.endpoint_settings_list._deserialize_aws_json_1_1(
                data["EndpointSettings"]
            )
        )
    return out
