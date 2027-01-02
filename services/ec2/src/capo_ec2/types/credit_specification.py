"""Generated from Smithy shape ``com.amazonaws.ec2#CreditSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CreditSpecification(TypedDict, closed=True):
    cpu_credits: NotRequired["capo_ec2.types.string.String"]
    """<p>The credit option for CPU usage of a T instance.</p> <p>Valid values: <code>standard</code> | <code>unlimited</code> </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreditSpecification:
    out: CreditSpecification = {}  # type: ignore[typeddict-item]
    child_cpu_credits = el.find("cpuCredits")
    if child_cpu_credits is not None:
        out["cpu_credits"] = str(child_cpu_credits.text or "")
    return out
