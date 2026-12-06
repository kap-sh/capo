"""Generated from Smithy shape ``com.amazonaws.rds#DescribeBranchesMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.branch_source_identifier
    import capo_rds.types.filter_list
    import capo_rds.types.marker
    import capo_rds.types.max_records


class DescribeBranchesMessage(TypedDict, closed=True):
    branch_name: NotRequired[
        "capo_rds.types.branch_source_identifier.BranchSourceIdentifier"
    ]
    """<p>The branch to describe. If you specify it, the response includes only that branch.</p> <p>Specify either the Amazon Resource Name (ARN) of the branch, or the name of the branch together with <code>DBClusterIdentifier</code>.</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.</p> </li> <li> <p>A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region.</p> </li> </ul>"""
    db_cluster_identifier: NotRequired[
        "capo_rds.types.branch_source_identifier.BranchSourceIdentifier"
    ]
    """<p>The name or Amazon Resource Name (ARN) of a root DB cluster. If you specify it, the response includes only branches of that DB cluster.</p> <p>Constraints: A DB cluster ARN must be the ARN of a DB cluster in your Amazon Web Services account and Amazon Web Services Region.</p>"""
    filters: NotRequired["capo_rds.types.filter_list.FilterList"]
    """<p>A filter that specifies one or more branches to describe.</p> <p>Supported Filters:</p> <ul> <li> <p> <code>root-db-cluster-identifier</code> – Accepts DB cluster names and DB cluster Amazon Resource Names (ARNs). The results list only includes branches of these DB clusters.</p> </li> <li> <p> <code>source-branch</code> – Accepts branch names and branch ARNs. The results list only includes branches created from these branches.</p> </li> <li> <p> <code>status</code> – Accepts branch statuses. The results list only includes branches with these statuses. For the valid values, see <code>Status</code> in <code>Branch</code>.</p> </li> </ul> <p>Each filter accepts up to 100 values.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>An optional pagination token from a previous <code>DescribeBranches</code> response. If you specify it, the response includes only records beyond the marker, up to the value that you specify in <code>MaxRecords</code>.</p>"""
    max_records: NotRequired["capo_rds.types.max_records.MaxRecords"]
    """<p>The maximum number of records to include in the response. If more records exist than the <code>MaxRecords</code> value that you specify, the response includes a pagination token called a marker that you can use to retrieve the remaining results.</p> <p>Default: 100</p> <p>Constraints: Minimum 20, maximum 100</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeBranchesMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "branch_name" in value:
        pairs.append((f"{key_prefix}BranchName", str(value["branch_name"])))
    if "db_cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
        )
    if "filters" in value:
        import capo_rds.types.filter_list

        capo_rds.types.filter_list.serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))


def deserialize_query(el: Element) -> DescribeBranchesMessage:
    out: DescribeBranchesMessage = {}  # type: ignore[typeddict-item]
    child_branch_name = el.find("BranchName")
    if child_branch_name is not None:
        out["branch_name"] = str(child_branch_name.text or "")
    child_db_cluster_identifier = el.find("DBClusterIdentifier")
    if child_db_cluster_identifier is not None:
        out["db_cluster_identifier"] = str(child_db_cluster_identifier.text or "")
    child_filters = el.find("Filters")
    if child_filters is not None:
        import capo_rds.types.filter_list

        out["filters"] = capo_rds.types.filter_list.deserialize_query(child_filters)
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_records = el.find("MaxRecords")
    if child_max_records is not None:
        out["max_records"] = int(child_max_records.text or "")
    return out
