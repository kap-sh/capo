"""Generated from Smithy shape ``com.amazonaws.ec2#StartVpcEndpointServicePrivateDnsVerificationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class StartVpcEndpointServicePrivateDnsVerificationResult(TypedDict, closed=True):
    return_value: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Returns <code>true</code> if the request succeeds; otherwise, it returns an error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> StartVpcEndpointServicePrivateDnsVerificationResult:
    out: StartVpcEndpointServicePrivateDnsVerificationResult = {}  # type: ignore[typeddict-item]
    child_return_value = el.find("return")
    if child_return_value is not None:
        out["return_value"] = (child_return_value.text or "").lower() == "true"
    return out
