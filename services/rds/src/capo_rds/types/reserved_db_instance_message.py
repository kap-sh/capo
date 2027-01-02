"""Generated from Smithy shape ``com.amazonaws.rds#ReservedDBInstanceMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.reserved_db_instance_list
    import capo_rds.types.string


class ReservedDBInstanceMessage(TypedDict, closed=True):
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    reserved_db_instances: NotRequired[
        "capo_rds.types.reserved_db_instance_list.ReservedDBInstanceList"
    ]
    """<p>A list of reserved DB instances.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedDBInstanceMessage:
    out: ReservedDBInstanceMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_reserved_db_instances = el.find("ReservedDBInstances")
    if child_reserved_db_instances is not None:
        import capo_rds.types.reserved_db_instance_list

        out["reserved_db_instances"] = (
            capo_rds.types.reserved_db_instance_list._deserialize_query(
                child_reserved_db_instances
            )
        )
    return out
