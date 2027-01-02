"""Generated from Smithy shape ``com.amazonaws.appsync#ListChannelNamespacesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.channel_namespaces
    import capo_appsync.types.pagination_token


class ListChannelNamespacesResponse(TypedDict, closed=True):
    channel_namespaces: NotRequired[
        "capo_appsync.types.channel_namespaces.ChannelNamespaces"
    ]
    """<p>The <code>ChannelNamespace</code> objects.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which you can use to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChannelNamespacesResponse:
    out: ListChannelNamespacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelNamespaces") is not None:
        import capo_appsync.types.channel_namespaces

        out["channel_namespaces"] = (
            capo_appsync.types.channel_namespaces._deserialize_json(
                data["channelNamespaces"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
