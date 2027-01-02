"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ListCustomPluginsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__list_of_custom_plugin_summary
    import capo_kafkaconnect.types.__string


class ListCustomPluginsResponse(TypedDict, closed=True):
    custom_plugins: NotRequired[
        "capo_kafkaconnect.types.__list_of_custom_plugin_summary.__listOfCustomPluginSummary"
    ]
    """<p>An array of custom plugin descriptions.</p>"""
    next_token: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>If the response of a ListCustomPlugins operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where the previous operation left off.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCustomPluginsResponse:
    out: ListCustomPluginsResponse = {}  # type: ignore[typeddict-item]
    if data.get("customPlugins") is not None:
        import capo_kafkaconnect.types.__list_of_custom_plugin_summary

        out["custom_plugins"] = (
            capo_kafkaconnect.types.__list_of_custom_plugin_summary._deserialize_json(
                data["customPlugins"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
