"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.policy


class GetBucketPolicyOutput(TypedDict, closed=True):
    policy: NotRequired["capo_s3.types.policy.Policy"]
    """<p>The bucket policy as a JSON document.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketPolicyOutput:
    out: GetBucketPolicyOutput = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        out["policy"] = str(child_policy.text or "")
    return out
