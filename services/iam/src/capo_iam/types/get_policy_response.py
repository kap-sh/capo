"""Generated from Smithy shape ``com.amazonaws.iam#GetPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy


class GetPolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_iam.types.policy.Policy"]
    """<p>A structure containing details about the policy.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetPolicyResponse:
    out: GetPolicyResponse = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        import capo_iam.types.policy

        out["policy"] = capo_iam.types.policy._deserialize_query(child_policy)
    return out
