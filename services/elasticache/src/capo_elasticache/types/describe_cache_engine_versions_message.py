"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeCacheEngineVersionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.string


class DescribeCacheEngineVersionsMessage(TypedDict, closed=True):
    engine: NotRequired["capo_elasticache.types.string.String"]
    """<p>The cache engine to return. Valid values: <code>memcached</code> | <code>redis</code> </p>"""
    engine_version: NotRequired["capo_elasticache.types.string.String"]
    """<p>The cache engine version to return.</p> <p>Example: <code>1.4.14</code> </p>"""
    cache_parameter_group_family: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of a specific cache parameter group family to return details for.</p> <p>Valid values are: <code>memcached1.4</code> | <code>memcached1.5</code> | <code>memcached1.6</code> | <code>redis2.6</code> | <code>redis2.8</code> | <code>redis3.2</code> | <code>redis4.0</code> | <code>redis5.0</code> | <code>redis6.x</code> | <code>redis6.2</code> | <code>redis7</code> | <code>valkey7</code> </p> <p>Constraints:</p> <ul> <li> <p>Must be 1 to 255 alphanumeric characters</p> </li> <li> <p>First character must be a letter</p> </li> <li> <p>Cannot end with a hyphen or contain two consecutive hyphens</p> </li> </ul>"""
    max_records: NotRequired["capo_elasticache.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, a marker is included in the response so that the remaining results can be retrieved.</p> <p>Default: 100</p> <p>Constraints: minimum 20; maximum 100.</p>"""
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    default_only: NotRequired["capo_elasticache.types.boolean.Boolean"]
    """<p>If <code>true</code>, specifies that only the default version of the specified engine or engine and major version combination is to be returned.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeCacheEngineVersionsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "engine_version" in value:
        pairs.append((f"{key_prefix}EngineVersion", str(value["engine_version"])))
    if "cache_parameter_group_family" in value:
        pairs.append(
            (
                f"{key_prefix}CacheParameterGroupFamily",
                str(value["cache_parameter_group_family"]),
            )
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "default_only" in value:
        pairs.append(
            (f"{key_prefix}DefaultOnly", "true" if value["default_only"] else "false")
        )
