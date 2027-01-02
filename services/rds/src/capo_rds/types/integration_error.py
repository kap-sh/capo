"""Generated from Smithy shape ``com.amazonaws.rds#IntegrationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class IntegrationError(TypedDict, closed=True):
    error_code: NotRequired["capo_rds.types.string.String"]
    """<p>The error code associated with the integration.</p>"""
    error_message: NotRequired["capo_rds.types.string.String"]
    """<p>A message explaining the error.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IntegrationError:
    out: IntegrationError = {}  # type: ignore[typeddict-item]
    child_error_code = el.find("ErrorCode")
    if child_error_code is not None:
        out["error_code"] = str(child_error_code.text or "")
    child_error_message = el.find("ErrorMessage")
    if child_error_message is not None:
        out["error_message"] = str(child_error_message.text or "")
    return out
