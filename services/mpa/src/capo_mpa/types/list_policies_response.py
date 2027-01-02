"""Generated from Smithy shape ``com.amazonaws.mpa#ListPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.policies
    import capo_mpa.types.token


class ListPoliciesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mpa.types.token.Token"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a next call to the operation to get more output. You can repeat this until the <code>NextToken</code> response element returns <code>null</code>.</p>"""
    policies: NotRequired["capo_mpa.types.policies.Policies"]
    """<p>An array of <code>Policy</code> objects. Contains a list of policies that define the permissions for team resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPoliciesResponse:
    out: ListPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Policies") is not None:
        import capo_mpa.types.policies

        out["policies"] = capo_mpa.types.policies._deserialize_json(data["Policies"])
    return out
