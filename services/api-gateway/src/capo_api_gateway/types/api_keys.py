"""Generated from Smithy shape ``com.amazonaws.apigateway#ApiKeys``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_api_key
    import capo_api_gateway.types.list_of_string
    import capo_api_gateway.types.string


class ApiKeys(TypedDict, closed=True):
    warnings: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>A list of warning messages logged during the import of API keys when the <code>failOnWarnings</code> option is set to true.</p>"""
    items: NotRequired["capo_api_gateway.types.list_of_api_key.ListOfApiKey"]
    """<p>The current page of elements from this collection.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiKeys:
    out: ApiKeys = {}  # type: ignore[typeddict-item]
    if data.get("warnings") is not None:
        import capo_api_gateway.types.list_of_string

        out["warnings"] = capo_api_gateway.types.list_of_string._deserialize_json(
            data["warnings"]
        )
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_api_key

        out["items"] = capo_api_gateway.types.list_of_api_key._deserialize_json(
            data["item"]
        )
    if data.get("position") is not None:
        out["position"] = data["position"]
    return out
