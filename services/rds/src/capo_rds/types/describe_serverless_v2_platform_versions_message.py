"""Generated from Smithy shape ``com.amazonaws.rds#DescribeServerlessV2PlatformVersionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.filter_list
    import capo_rds.types.integer_optional
    import capo_rds.types.string


class DescribeServerlessV2PlatformVersionsMessage(TypedDict, closed=True):
    serverless_v2_platform_version: NotRequired["capo_rds.types.string.String"]
    """<p>A specific platform version to return details for.</p> <p>Example: <code>3</code> </p>"""
    engine: NotRequired["capo_rds.types.string.String"]
    """<p>The database engine to return platform version details for.</p> <p>Valid Values:</p> <ul> <li> <p> <code>aurora-mysql</code> </p> </li> <li> <p> <code>aurora-postgresql</code> </p> </li> </ul>"""
    filters: NotRequired["capo_rds.types.filter_list.FilterList"]
    """<p>This parameter isn't currently supported.</p>"""
    default_only: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to return only the default platform versions for each engine. The default platform version is the version used for new DB clusters.</p>"""
    include_all: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to also include platform versions which are no longer in use.</p>"""
    max_records: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more than the <code>MaxRecords</code> value is available, a pagination token called a marker is included in the response so you can retrieve the remaining results.</p> <p>Default: 20</p> <p>Constraints: Minimum 1, maximum 200.</p>"""
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeServerlessV2PlatformVersionsMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "serverless_v2_platform_version" in value:
        pairs.append(
            (
                f"{key_prefix}ServerlessV2PlatformVersion",
                str(value["serverless_v2_platform_version"]),
            )
        )
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "filters" in value:
        import capo_rds.types.filter_list

        capo_rds.types.filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "default_only" in value:
        pairs.append(
            (f"{key_prefix}DefaultOnly", "true" if value["default_only"] else "false")
        )
    if "include_all" in value:
        pairs.append(
            (f"{key_prefix}IncludeAll", "true" if value["include_all"] else "false")
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
