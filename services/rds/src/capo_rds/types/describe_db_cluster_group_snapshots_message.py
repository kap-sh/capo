"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterGroupSnapshotsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_snapshot_identifier
    import capo_rds.types.db_cluster_group_snapshot_type
    import capo_rds.types.filter_list
    import capo_rds.types.integer_optional
    import capo_rds.types.string


class DescribeDBClusterGroupSnapshotsMessage(TypedDict, closed=True):
    db_cluster_group_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    ]
    """<p>The identifier of a DB cluster group. If you specify it, Amazon RDS returns only snapshots of that DB cluster group.</p>"""
    db_cluster_group_snapshot_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_identifier.DBClusterGroupSnapshotIdentifier"
    ]
    """<p>The identifier of a DB cluster group snapshot. If you specify it, Amazon RDS returns only information about that snapshot.</p>"""
    snapshot_type: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_type.DBClusterGroupSnapshotType"
    ]
    """<p>The type of DB cluster group snapshots to return.</p> <p>Valid Values:</p> <ul> <li> <p> <code>manual</code> - Snapshots that you created.</p> </li> <li> <p> <code>automated</code> - Snapshots that Amazon RDS created as automated backups.</p> </li> <li> <p> <code>awsbackup</code> - Snapshots that Amazon Web Services Backup created.</p> </li> </ul>"""
    max_records: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.</p> <p>Default: If you don't specify this parameter, the response includes up to 100 records.</p> <p>Constraints: Minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>An optional pagination token provided by a previous <code>DescribeDBClusterGroupSnapshots</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    filters: NotRequired["capo_rds.types.filter_list.FilterList"]
    """<p>A filter that specifies one or more DB cluster group snapshots to describe.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeDBClusterGroupSnapshotsMessage,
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
    if "db_cluster_group_snapshot_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupSnapshotIdentifier",
                str(value["db_cluster_group_snapshot_identifier"]),
            )
        )
    if "snapshot_type" in value:
        import capo_rds.types.db_cluster_group_snapshot_type

        capo_rds.types.db_cluster_group_snapshot_type.serialize_query(
            value["snapshot_type"], pairs, f"{key_prefix}SnapshotType"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "filters" in value:
        import capo_rds.types.filter_list

        capo_rds.types.filter_list.serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )


def deserialize_query(el: Element) -> DescribeDBClusterGroupSnapshotsMessage:
    out: DescribeDBClusterGroupSnapshotsMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    child_db_cluster_group_snapshot_identifier = el.find(
        "DBClusterGroupSnapshotIdentifier"
    )
    if child_db_cluster_group_snapshot_identifier is not None:
        out["db_cluster_group_snapshot_identifier"] = str(
            child_db_cluster_group_snapshot_identifier.text or ""
        )
    child_snapshot_type = el.find("SnapshotType")
    if child_snapshot_type is not None:
        import capo_rds.types.db_cluster_group_snapshot_type

        out["snapshot_type"] = (
            capo_rds.types.db_cluster_group_snapshot_type.deserialize_query(
                child_snapshot_type
            )
        )
    child_max_records = el.find("MaxRecords")
    if child_max_records is not None:
        out["max_records"] = int(child_max_records.text or "")
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_filters = el.find("Filters")
    if child_filters is not None:
        import capo_rds.types.filter_list

        out["filters"] = capo_rds.types.filter_list.deserialize_query(child_filters)
    return out
