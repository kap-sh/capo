"""Generated from Smithy shape ``com.amazonaws.autoscaling#SuspendedProcess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.xml_string_max_len255


class SuspendedProcess(TypedDict, closed=True):
    process_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the suspended process.</p>"""
    suspension_reason: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The reason that the process was suspended.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SuspendedProcess:
    out: SuspendedProcess = {}  # type: ignore[typeddict-item]
    child_process_name = el.find("ProcessName")
    if child_process_name is not None:
        out["process_name"] = str(child_process_name.text or "")
    child_suspension_reason = el.find("SuspensionReason")
    if child_suspension_reason is not None:
        out["suspension_reason"] = str(child_suspension_reason.text or "")
    return out
