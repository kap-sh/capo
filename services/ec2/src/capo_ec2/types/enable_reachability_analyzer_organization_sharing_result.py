"""Generated from Smithy shape ``com.amazonaws.ec2#EnableReachabilityAnalyzerOrganizationSharingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class EnableReachabilityAnalyzerOrganizationSharingResult(TypedDict, closed=True):
    return_value: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Returns <code>true</code> if the request succeeds; otherwise, returns an error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> EnableReachabilityAnalyzerOrganizationSharingResult:
    out: EnableReachabilityAnalyzerOrganizationSharingResult = {}  # type: ignore[typeddict-item]
    child_return_value = el.find("returnValue")
    if child_return_value is not None:
        out["return_value"] = (child_return_value.text or "").lower() == "true"
    return out
