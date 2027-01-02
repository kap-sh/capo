"""Generated from Smithy shape ``com.amazonaws.mpa#ListResourcePoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.list_resource_policies_response_resource_policies
    import capo_mpa.types.token


class ListResourcePoliciesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mpa.types.token.Token"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a next call to the operation to get more output. You can repeat this until the <code>NextToken</code> response element returns <code>null</code>.</p>"""
    resource_policies: NotRequired[
        "capo_mpa.types.list_resource_policies_response_resource_policies.ListResourcePoliciesResponseResourcePolicies"
    ]
    """<p>An array of <code>ListResourcePoliciesResponseResourcePolicy</code> objects. Contains details about the policy for the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourcePoliciesResponse:
    out: ListResourcePoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ResourcePolicies") is not None:
        import capo_mpa.types.list_resource_policies_response_resource_policies

        out["resource_policies"] = (
            capo_mpa.types.list_resource_policies_response_resource_policies._deserialize_json(
                data["ResourcePolicies"]
            )
        )
    return out
