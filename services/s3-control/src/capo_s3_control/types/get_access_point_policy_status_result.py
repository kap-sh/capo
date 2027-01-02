"""Generated from Smithy shape ``com.amazonaws.s3control#GetAccessPointPolicyStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.policy_status


class GetAccessPointPolicyStatusResult(TypedDict, closed=True):
    policy_status: NotRequired["capo_s3_control.types.policy_status.PolicyStatus"]
    """<p>Indicates the current policy status of the specified access point.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetAccessPointPolicyStatusResult:
    out: GetAccessPointPolicyStatusResult = {}  # type: ignore[typeddict-item]
    child_policy_status = el.find("PolicyStatus")
    if child_policy_status is not None:
        import capo_s3_control.types.policy_status

        out["policy_status"] = capo_s3_control.types.policy_status._deserialize_xml(
            child_policy_status
        )
    return out
