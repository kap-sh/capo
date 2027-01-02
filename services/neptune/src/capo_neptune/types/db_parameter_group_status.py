"""Generated from Smithy shape ``com.amazonaws.neptune#DBParameterGroupStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string


class DBParameterGroupStatus(TypedDict, closed=True):
    db_parameter_group_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the DB parameter group.</p>"""
    parameter_apply_status: NotRequired["capo_neptune.types.string.String"]
    """<p>The status of parameter updates.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBParameterGroupStatus:
    out: DBParameterGroupStatus = {}  # type: ignore[typeddict-item]
    child_db_parameter_group_name = el.find("DBParameterGroupName")
    if child_db_parameter_group_name is not None:
        out["db_parameter_group_name"] = str(child_db_parameter_group_name.text or "")
    child_parameter_apply_status = el.find("ParameterApplyStatus")
    if child_parameter_apply_status is not None:
        out["parameter_apply_status"] = str(child_parameter_apply_status.text or "")
    return out
