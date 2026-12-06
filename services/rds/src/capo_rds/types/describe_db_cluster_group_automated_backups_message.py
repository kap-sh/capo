"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterGroupAutomatedBackupsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_marker
    import capo_rds.types.db_cluster_group_max_records
    import capo_rds.types.db_cluster_group_resource_id
    import capo_rds.types.filter_list


class DescribeDBClusterGroupAutomatedBackupsMessage(TypedDict, closed=True):
    db_cluster_group_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    ]
    """<p>The user-supplied identifier of the DB cluster group. If you specify it, Amazon RDS returns the automated backups of DB cluster groups with this identifier, including retained automated backups of deleted DB cluster groups.</p> <p>You can't specify both <code>DBClusterGroupIdentifier</code> and <code>DBClusterGroupResourceId</code>.</p>"""
    db_cluster_group_resource_id: NotRequired[
        "capo_rds.types.db_cluster_group_resource_id.DBClusterGroupResourceId"
    ]
    """<p>The resource ID of the DB cluster group. Use the resource ID for a DB cluster group that was deleted.</p>"""
    filters: NotRequired["capo_rds.types.filter_list.FilterList"]
    """<p>A filter that specifies one or more automated backups to describe.</p>"""
    max_records: NotRequired[
        "capo_rds.types.db_cluster_group_max_records.DBClusterGroupMaxRecords"
    ]
    """<p>The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.</p> <p>Default: If you don't specify this parameter, the response includes up to 100 records.</p> <p>Constraints: Minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_rds.types.db_cluster_group_marker.DBClusterGroupMarker"]
    """<p>An optional pagination token provided by a previous <code>DescribeDBClusterGroupAutomatedBackups</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeDBClusterGroupAutomatedBackupsMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupIdentifier",
                str(value["db_cluster_group_identifier"]),
            )
        )
    if "db_cluster_group_resource_id" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupResourceId",
                str(value["db_cluster_group_resource_id"]),
            )
        )
    if "filters" in value:
        import capo_rds.types.filter_list

        capo_rds.types.filter_list.serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))


def deserialize_query(el: Element) -> DescribeDBClusterGroupAutomatedBackupsMessage:
    out: DescribeDBClusterGroupAutomatedBackupsMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    child_db_cluster_group_resource_id = el.find("DBClusterGroupResourceId")
    if child_db_cluster_group_resource_id is not None:
        out["db_cluster_group_resource_id"] = str(
            child_db_cluster_group_resource_id.text or ""
        )
    child_filters = el.find("Filters")
    if child_filters is not None:
        import capo_rds.types.filter_list

        out["filters"] = capo_rds.types.filter_list.deserialize_query(child_filters)
    child_max_records = el.find("MaxRecords")
    if child_max_records is not None:
        out["max_records"] = int(child_max_records.text or "")
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
