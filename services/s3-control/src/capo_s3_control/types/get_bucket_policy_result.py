"""Generated from Smithy shape ``com.amazonaws.s3control#GetBucketPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.policy


class GetBucketPolicyResult(TypedDict, closed=True):
    policy: NotRequired["capo_s3_control.types.policy.Policy"]
    """<p>The policy of the Outposts bucket.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketPolicyResult:
    out: GetBucketPolicyResult = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        out["policy"] = str(child_policy.text or "")
    return out
