"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListLinkRoutingRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_routing_rule_list


class ListLinkRoutingRulesResponse(TypedDict, closed=True):
    rules: NotRequired[
        "capo_rtbfabric.types.link_routing_rule_list.LinkRoutingRuleList"
    ]
    """<p>The list of routing rules for the link.</p>"""
    next_token: NotRequired["str"]
    """<p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLinkRoutingRulesResponse:
    out: ListLinkRoutingRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("rules") is not None:
        import capo_rtbfabric.types.link_routing_rule_list

        out["rules"] = capo_rtbfabric.types.link_routing_rule_list._deserialize_json(
            data["rules"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
