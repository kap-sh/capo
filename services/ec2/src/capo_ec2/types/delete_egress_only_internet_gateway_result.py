"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteEgressOnlyInternetGatewayResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class DeleteEgressOnlyInternetGatewayResult(TypedDict, closed=True):
    return_code: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Returns <code>true</code> if the request succeeds; otherwise, it returns an error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteEgressOnlyInternetGatewayResult:
    out: DeleteEgressOnlyInternetGatewayResult = {}  # type: ignore[typeddict-item]
    child_return_code = el.find("returnCode")
    if child_return_code is not None:
        out["return_code"] = (child_return_code.text or "").lower() == "true"
    return out
