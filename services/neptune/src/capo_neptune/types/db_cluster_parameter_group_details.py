"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterParameterGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.parameters_list
    import capo_neptune.types.string


class DBClusterParameterGroupDetails(TypedDict, closed=True):
    parameters: NotRequired["capo_neptune.types.parameters_list.ParametersList"]
    """<p>Provides a list of parameters for the DB cluster parameter group.</p>"""
    marker: NotRequired["capo_neptune.types.string.String"]
    """<p> An optional pagination token provided by a previous DescribeDBClusterParameters request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code> .</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterParameterGroupDetails:
    out: DBClusterParameterGroupDetails = {}  # type: ignore[typeddict-item]
    child_parameters = el.find("Parameters")
    if child_parameters is not None:
        import capo_neptune.types.parameters_list

        out["parameters"] = capo_neptune.types.parameters_list._deserialize_query(
            child_parameters
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
