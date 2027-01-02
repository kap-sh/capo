"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#GetContactPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.policy
    import capo_ssm_contacts.types.ssm_contacts_arn


class GetContactPolicyResult(TypedDict, closed=True):
    contact_arn: NotRequired["capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"]
    """<p>The ARN of the contact or escalation plan.</p>"""
    policy: NotRequired["capo_ssm_contacts.types.policy.Policy"]
    """<p>Details about the resource policy attached to the contact or escalation plan.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContactPolicyResult:
    out: GetContactPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("ContactArn") is not None:
        out["contact_arn"] = data["ContactArn"]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
