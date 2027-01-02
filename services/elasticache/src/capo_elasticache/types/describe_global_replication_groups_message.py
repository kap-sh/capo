"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeGlobalReplicationGroupsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean_optional
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.string


class DescribeGlobalReplicationGroupsMessage(TypedDict, closed=True):
    global_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Global datastore</p>"""
    max_records: NotRequired["capo_elasticache.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. </p>"""
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""
    show_member_info: NotRequired[
        "capo_elasticache.types.boolean_optional.BooleanOptional"
    ]
    """<p>Returns the list of members that comprise the Global datastore.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeGlobalReplicationGroupsMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "global_replication_group_id" in value:
        pairs.append(
            (
                f"{key_prefix}GlobalReplicationGroupId",
                str(value["global_replication_group_id"]),
            )
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "show_member_info" in value:
        pairs.append(
            (
                f"{key_prefix}ShowMemberInfo",
                "true" if value["show_member_info"] else "false",
            )
        )
