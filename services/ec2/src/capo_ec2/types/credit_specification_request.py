"""Generated from Smithy shape ``com.amazonaws.ec2#CreditSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class CreditSpecificationRequest(TypedDict, closed=True):
    cpu_credits: NotRequired["capo_ec2.types.string.String"]
    """<p>The credit option for CPU usage of a T instance.</p> <p>Valid values: <code>standard</code> | <code>unlimited</code> </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreditSpecificationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cpu_credits" in value:
        pairs.append((f"{key_prefix}CpuCredits", str(value["cpu_credits"])))
