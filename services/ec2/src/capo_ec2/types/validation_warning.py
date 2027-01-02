"""Generated from Smithy shape ``com.amazonaws.ec2#ValidationWarning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.error_set


class ValidationWarning(TypedDict, closed=True):
    errors: NotRequired["capo_ec2.types.error_set.ErrorSet"]
    """<p>The error codes and error messages.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ValidationWarning:
    out: ValidationWarning = {}  # type: ignore[typeddict-item]
    child_errors = el.find("errorSet")
    if child_errors is not None:
        import capo_ec2.types.error_set

        out["errors"] = capo_ec2.types.error_set._deserialize_ec2_query(child_errors)
    return out
