"""Generated from Smithy shape ``com.amazonaws.mpa#ListPolicyVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.policy_versions
    import capo_mpa.types.token


class ListPolicyVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mpa.types.token.Token"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a next call to the operation to get more output. You can repeat this until the <code>NextToken</code> response element returns <code>null</code>.</p>"""
    policy_versions: NotRequired["capo_mpa.types.policy_versions.PolicyVersions"]
    """<p>An array of <code>PolicyVersionSummary</code> objects. Contains details for the version of the policies that define the permissions for team resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPolicyVersionsResponse:
    out: ListPolicyVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PolicyVersions") is not None:
        import capo_mpa.types.policy_versions

        out["policy_versions"] = capo_mpa.types.policy_versions._deserialize_json(
            data["PolicyVersions"]
        )
    return out
