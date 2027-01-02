"""Generated from Smithy shape ``com.amazonaws.dynamodb#GetResourcePolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.policy_revision_id
    import capo_dynamodb.types.resource_policy


class GetResourcePolicyOutput(TypedDict, closed=True):
    policy: NotRequired["capo_dynamodb.types.resource_policy.ResourcePolicy"]
    """<p>The resource-based policy document attached to the resource, which can be a table or stream, in JSON format.</p>"""
    revision_id: NotRequired["capo_dynamodb.types.policy_revision_id.PolicyRevisionId"]
    """<p>A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to always use string comparison logic.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetResourcePolicyOutput:
    out: GetResourcePolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    if data.get("RevisionId") is not None:
        out["revision_id"] = data["RevisionId"]
    return out
