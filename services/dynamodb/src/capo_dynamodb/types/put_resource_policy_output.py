"""Generated from Smithy shape ``com.amazonaws.dynamodb#PutResourcePolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.policy_revision_id


class PutResourcePolicyOutput(TypedDict, closed=True):
    revision_id: NotRequired["capo_dynamodb.types.policy_revision_id.PolicyRevisionId"]
    """<p>A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to always use string comparison logic.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> PutResourcePolicyOutput:
    out: PutResourcePolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("RevisionId") is not None:
        out["revision_id"] = data["RevisionId"]
    return out
