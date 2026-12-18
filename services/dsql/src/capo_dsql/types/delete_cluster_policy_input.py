"""Generated from Smithy shape ``com.amazonaws.dsql#DeleteClusterPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.client_token
    import capo_dsql.types.cluster_id
    import capo_dsql.types.policy_version


class DeleteClusterPolicyInput(TypedDict, closed=True):
    identifier: "capo_dsql.types.cluster_id.ClusterId"
    expected_policy_version: NotRequired["capo_dsql.types.policy_version.PolicyVersion"]
    """<p>The expected version of the policy to delete. This parameter ensures that you're deleting the correct version of the policy and helps prevent accidental deletions.</p>"""
    client_token: NotRequired["capo_dsql.types.client_token.ClientToken"]


# --- restJson1 ser/de ---
def serialize_json(value: DeleteClusterPolicyInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteClusterPolicyInput:
    out: DeleteClusterPolicyInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("expectedPolicyVersion") is not None:
        out["expected_policy_version"] = data["expectedPolicyVersion"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
