"""Generated from Smithy shape ``com.amazonaws.xray#ListResourcePoliciesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.resource_policy_list
    import capo_xray.types.resource_policy_next_token


class ListResourcePoliciesResult(TypedDict, closed=True):
    resource_policies: NotRequired[
        "capo_xray.types.resource_policy_list.ResourcePolicyList"
    ]
    """<p>The list of resource policies in the target Amazon Web Services account.</p>"""
    next_token: NotRequired[
        "capo_xray.types.resource_policy_next_token.ResourcePolicyNextToken"
    ]
    """<p>Pagination token. Not currently supported.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourcePoliciesResult:
    out: ListResourcePoliciesResult = {}  # type: ignore[typeddict-item]
    if data.get("ResourcePolicies") is not None:
        import capo_xray.types.resource_policy_list

        out["resource_policies"] = (
            capo_xray.types.resource_policy_list._deserialize_json(
                data["ResourcePolicies"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
