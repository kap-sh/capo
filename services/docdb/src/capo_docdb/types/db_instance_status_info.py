"""Generated from Smithy shape ``com.amazonaws.docdb#DBInstanceStatusInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.boolean
    import capo_docdb.types.string


class DBInstanceStatusInfo(TypedDict, closed=True):
    status_type: NotRequired["capo_docdb.types.string.String"]
    """<p>This value is currently "<code>read replication</code>."</p>"""
    normal: NotRequired["capo_docdb.types.boolean.Boolean"]
    """<p>A Boolean value that is <code>true</code> if the instance is operating normally, or <code>false</code> if the instance is in an error state.</p>"""
    status: NotRequired["capo_docdb.types.string.String"]
    """<p>Status of the instance. For a <code>StatusType</code> of read replica, the values can be <code>replicating</code>, error, <code>stopped</code>, or <code>terminated</code>.</p>"""
    message: NotRequired["capo_docdb.types.string.String"]
    """<p>Details of the error if there is an error for the instance. If the instance is not in an error state, this value is blank.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBInstanceStatusInfo:
    out: DBInstanceStatusInfo = {}  # type: ignore[typeddict-item]
    child_status_type = el.find("StatusType")
    if child_status_type is not None:
        out["status_type"] = str(child_status_type.text or "")
    child_normal = el.find("Normal")
    if child_normal is not None:
        out["normal"] = (child_normal.text or "").lower() == "true"
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
