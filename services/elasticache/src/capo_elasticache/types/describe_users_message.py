"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeUsersMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.engine_type
    import capo_elasticache.types.filter_list
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.string
    import capo_elasticache.types.user_id


class DescribeUsersMessage(TypedDict, closed=True):
    engine: NotRequired["capo_elasticache.types.engine_type.EngineType"]
    """<p>The engine. </p>"""
    user_id: NotRequired["capo_elasticache.types.user_id.UserId"]
    """<p>The ID of the user.</p>"""
    filters: NotRequired["capo_elasticache.types.filter_list.FilterList"]
    """<p>Filter to determine the list of User IDs to return.</p>"""
    max_records: NotRequired["capo_elasticache.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. </p>"""
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. ></p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeUsersMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "user_id" in value:
        pairs.append((f"{key_prefix}UserId", str(value["user_id"])))
    if "filters" in value:
        import capo_elasticache.types.filter_list

        capo_elasticache.types.filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
