"""Generated from Smithy shape ``com.amazonaws.coda#PutAccessGroupPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn
    import capo_coda.types.client_token
    import capo_coda.types.policy_document


class PutAccessGroupPolicyInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group whose resource policy to set.</p>"""
    policy_document: "capo_coda.types.policy_document.PolicyDocument"
    """<p>The resource policy to set, in JSON format. Every principal that the policy names must exist. Specify an empty string to reset the access group to its default policy.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutAccessGroupPolicyInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["AccessGroupArn"] = value["access_group_arn"]
    out["PolicyDocument"] = value["policy_document"]
    return out
