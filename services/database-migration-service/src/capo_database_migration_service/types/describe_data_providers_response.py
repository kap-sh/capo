"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeDataProvidersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.data_provider_list
    import capo_database_migration_service.types.string


class DescribeDataProvidersResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p> <p>If <code>Marker</code> is returned by a previous response, there are more results available. The value of <code>Marker</code> is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged.</p>"""
    data_providers: NotRequired[
        "capo_database_migration_service.types.data_provider_list.DataProviderList"
    ]
    """<p>A description of data providers.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDataProvidersResponse:
    out: DescribeDataProvidersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("DataProviders") is not None:
        import capo_database_migration_service.types.data_provider_list

        out["data_providers"] = (
            capo_database_migration_service.types.data_provider_list._deserialize_aws_json_1_1(
                data["DataProviders"]
            )
        )
    return out
