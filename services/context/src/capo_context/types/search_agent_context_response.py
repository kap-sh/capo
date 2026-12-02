"""Generated from Smithy shape ``com.amazonaws.context#SearchAgentContextResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.authorization_required
    import capo_context.types.search_agent_context_result_list


class SearchAgentContextResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>Pagination cursor for the next page. Absent when there are no more results.</p>"""
    items: "capo_context.types.search_agent_context_result_list.SearchAgentContextResultList"
    """<p>The matching entities, ranked by relevance.</p>"""
    authorization_required: NotRequired[
        "capo_context.types.authorization_required.AuthorizationRequired"
    ]
    """<p>Present when the end user must authorize access to a third-party resource before the search can run. In that case, <code>items</code> is empty. Show <code>authorizationUrl</code> to the end user, and retry after the user consents. Through the agent context's MCP server, you receive this as an MCP elicitation request that contains the URL.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchAgentContextResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    import capo_context.types.search_agent_context_result_list

    out["items"] = capo_context.types.search_agent_context_result_list.serialize_cbor(
        value["items"]
    )
    if "authorization_required" in value:
        import capo_context.types.authorization_required

        out["authorizationRequired"] = (
            capo_context.types.authorization_required.serialize_cbor(
                value["authorization_required"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> SearchAgentContextResponse:
    out: SearchAgentContextResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_context.types.search_agent_context_result_list

        out["items"] = (
            capo_context.types.search_agent_context_result_list.deserialize_cbor(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("authorizationRequired") is not None:
        import capo_context.types.authorization_required

        out["authorization_required"] = (
            capo_context.types.authorization_required.deserialize_cbor(
                data["authorizationRequired"]
            )
        )
    return out


def redact_sensitive(value: SearchAgentContextResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_context.types.search_agent_context_result_list

        out["items"] = (
            capo_context.types.search_agent_context_result_list.redact_sensitive(
                value["items"]
            )
        )
    if "authorization_required" in value:
        import capo_context.types.authorization_required

        out["authorization_required"] = (
            capo_context.types.authorization_required.redact_sensitive(
                value["authorization_required"]
            )
        )
    return out
