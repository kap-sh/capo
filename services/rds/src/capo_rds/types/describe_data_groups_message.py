"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDataGroupsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.filter_list
    import capo_rds.types.integer_optional
    import capo_rds.types.marker


class DescribeDataGroupsMessage(TypedDict, closed=True):
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The data group to describe. If you specify this parameter, Amazon RDS returns only information about that data group. You can specify:</p> <ul> <li> <p>The data group identifier.</p> </li> <li> <p>The data group ARN.</p> </li> </ul>"""
    db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of a DB cluster. If you specify this parameter, Amazon RDS returns only the data groups in that DB cluster.</p>"""
    filters: NotRequired["capo_rds.types.filter_list.FilterList"]
    """<p>A filter that specifies one or more data groups to describe.</p> <p>Supported Filters:</p> <ul> <li> <p> <code>datagroup-id</code> – Accepts data group identifiers. The results list only includes information about the data groups identified by these identifiers.</p> </li> <li> <p> <code>datagroup-name</code> – Accepts data group names. The results list only includes information about the data groups with these names.</p> </li> <li> <p> <code>db-cluster-id</code> – Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the data groups in the DB clusters identified by these ARNs or identifiers.</p> </li> <li> <p> <code>target-db-cluster-id</code> – Accepts DB cluster identifiers and DB cluster ARNs. The results list only includes information about the data groups that are being moved to the DB clusters identified by these ARNs or identifiers.</p> </li> <li> <p> <code>datagroup-status</code> – Accepts data group statuses. The results list only includes information about the data groups with these statuses.</p> </li> </ul>"""
    max_records: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.</p> <p>Default: 100</p> <p>Constraints: Minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>An optional pagination token provided by a previous <code>DescribeDataGroups</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeDataGroupsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_group_identifier" in value:
        pairs.append(
            (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
        )
    if "db_cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
        )
    if "filters" in value:
        import capo_rds.types.filter_list

        capo_rds.types.filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
