"""Generated from Smithy shape ``com.amazonaws.apigateway#ApiKeyIds``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_string


class ApiKeyIds(TypedDict, closed=True):
    ids: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>A list of all the ApiKey identifiers.</p>"""
    warnings: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>A list of warning messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiKeyIds:
    out: ApiKeyIds = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_api_gateway.types.list_of_string

        out["ids"] = capo_api_gateway.types.list_of_string._deserialize_json(
            data["ids"]
        )
    if data.get("warnings") is not None:
        import capo_api_gateway.types.list_of_string

        out["warnings"] = capo_api_gateway.types.list_of_string._deserialize_json(
            data["warnings"]
        )
    return out
