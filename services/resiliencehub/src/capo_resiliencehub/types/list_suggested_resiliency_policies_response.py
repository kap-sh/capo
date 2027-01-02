"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ListSuggestedResiliencyPoliciesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.next_token
    import capo_resiliencehub.types.resiliency_policies


class ListSuggestedResiliencyPoliciesResponse(TypedDict, closed=True):
    resiliency_policies: (
        "capo_resiliencehub.types.resiliency_policies.ResiliencyPolicies"
    )
    """<p>The suggested resiliency policies for the Resilience Hub applications.</p>"""
    next_token: NotRequired["capo_resiliencehub.types.next_token.NextToken"]
    """<p>Token for the next set of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSuggestedResiliencyPoliciesResponse:
    out: ListSuggestedResiliencyPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyPolicies") is not None:
        import capo_resiliencehub.types.resiliency_policies

        out["resiliency_policies"] = (
            capo_resiliencehub.types.resiliency_policies._deserialize_json(
                data["resiliencyPolicies"]
            )
        )
    else:
        out["resiliency_policies"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListSuggestedResiliencyPoliciesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "resiliency_policies" in value:
        import capo_resiliencehub.types.resiliency_policies

        out["resiliency_policies"] = (
            capo_resiliencehub.types.resiliency_policies._redact_sensitive(
                value["resiliency_policies"]
            )
        )
    return out
