"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeEngineVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.engine_version_list
    import capo_database_migration_service.types.string


class DescribeEngineVersionsResponse(TypedDict, closed=True):
    engine_versions: NotRequired[
        "capo_database_migration_service.types.engine_version_list.EngineVersionList"
    ]
    """<p>Returned <code>EngineVersion</code> objects that describe the replication instance engine versions used in the project.</p>"""
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEngineVersionsResponse:
    out: DescribeEngineVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EngineVersions") is not None:
        import capo_database_migration_service.types.engine_version_list

        out["engine_versions"] = (
            capo_database_migration_service.types.engine_version_list._deserialize_aws_json_1_1(
                data["EngineVersions"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
