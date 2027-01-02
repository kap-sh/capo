"""Generated from Smithy shape ``com.amazonaws.redshift#SupportedOperation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string


class SupportedOperation(TypedDict, closed=True):
    operation_name: NotRequired["capo_redshift.types.string.String"]
    """<p>A list of the supported operations.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SupportedOperation:
    out: SupportedOperation = {}  # type: ignore[typeddict-item]
    child_operation_name = el.find("OperationName")
    if child_operation_name is not None:
        out["operation_name"] = str(child_operation_name.text or "")
    return out
