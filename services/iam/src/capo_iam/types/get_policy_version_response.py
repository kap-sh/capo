"""Generated from Smithy shape ``com.amazonaws.iam#GetPolicyVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy_version


class GetPolicyVersionResponse(TypedDict, closed=True):
    policy_version: NotRequired["capo_iam.types.policy_version.PolicyVersion"]
    """<p>A structure containing details about the policy version.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetPolicyVersionResponse:
    out: GetPolicyVersionResponse = {}  # type: ignore[typeddict-item]
    child_policy_version = el.find("PolicyVersion")
    if child_policy_version is not None:
        import capo_iam.types.policy_version

        out["policy_version"] = capo_iam.types.policy_version._deserialize_query(
            child_policy_version
        )
    return out
