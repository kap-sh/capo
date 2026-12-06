"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_list
    import capo_rds.types.string


class DescribeDBClusterGroupsResponse(TypedDict, closed=True):
    db_cluster_groups: NotRequired[
        "capo_rds.types.db_cluster_group_list.DBClusterGroupList"
    ]
    """<p>A list of DB cluster groups.</p>"""
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>A pagination token that can be used in a later <code>DescribeDBClusterGroups</code> request.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeDBClusterGroupsResponse, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_groups" in value:
        import capo_rds.types.db_cluster_group_list

        capo_rds.types.db_cluster_group_list.serialize_query(
            value["db_cluster_groups"], pairs, f"{key_prefix}DBClusterGroups"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))


def deserialize_query(el: Element) -> DescribeDBClusterGroupsResponse:
    out: DescribeDBClusterGroupsResponse = {}  # type: ignore[typeddict-item]
    child_db_cluster_groups = el.find("DBClusterGroups")
    if child_db_cluster_groups is not None:
        import capo_rds.types.db_cluster_group_list

        out["db_cluster_groups"] = (
            capo_rds.types.db_cluster_group_list.deserialize_query(
                child_db_cluster_groups
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
