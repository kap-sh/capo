"""Generated from Smithy shape ``com.amazonaws.rds#DBSubnetGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_subnet_groups
    import capo_rds.types.string


class DBSubnetGroupMessage(TypedDict, closed=True):
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    db_subnet_groups: NotRequired["capo_rds.types.db_subnet_groups.DBSubnetGroups"]
    """<p>A list of <code>DBSubnetGroup</code> instances.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBSubnetGroupMessage:
    out: DBSubnetGroupMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_db_subnet_groups = el.find("DBSubnetGroups")
    if child_db_subnet_groups is not None:
        import capo_rds.types.db_subnet_groups

        out["db_subnet_groups"] = capo_rds.types.db_subnet_groups._deserialize_query(
            child_db_subnet_groups
        )
    return out
