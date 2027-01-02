"""Generated from Smithy shape ``com.amazonaws.appsync#GetChannelNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.channel_namespace


class GetChannelNamespaceResponse(TypedDict, closed=True):
    channel_namespace: NotRequired[
        "capo_appsync.types.channel_namespace.ChannelNamespace"
    ]
    """<p>The <code>ChannelNamespace</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChannelNamespaceResponse:
    out: GetChannelNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelNamespace") is not None:
        import capo_appsync.types.channel_namespace

        out["channel_namespace"] = (
            capo_appsync.types.channel_namespace._deserialize_json(
                data["channelNamespace"]
            )
        )
    return out
