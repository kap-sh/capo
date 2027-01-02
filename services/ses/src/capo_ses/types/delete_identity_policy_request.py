"""Generated from Smithy shape ``com.amazonaws.ses#DeleteIdentityPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.identity
    import capo_ses.types.policy_name


class DeleteIdentityPolicyRequest(TypedDict, closed=True):
    identity: "capo_ses.types.identity.Identity"
    """<p>The identity that is associated with the policy to delete. You can specify the identity by using its name or by using its Amazon Resource Name (ARN). Examples: <code>user@example.com</code>, <code>example.com</code>, <code>arn:aws:ses:us-east-1:123456789012:identity/example.com</code>.</p> <p>To successfully call this operation, you must own the identity.</p>"""
    policy_name: "capo_ses.types.policy_name.PolicyName"
    """<p>The name of the policy to be deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteIdentityPolicyRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Identity", str(value["identity"])))
    pairs.append((f"{key_prefix}PolicyName", str(value["policy_name"])))
