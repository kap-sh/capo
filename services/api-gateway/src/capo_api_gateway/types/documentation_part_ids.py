"""Generated from Smithy shape ``com.amazonaws.apigateway#DocumentationPartIds``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_string


class DocumentationPartIds(TypedDict, closed=True):
    ids: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>A list of the returned documentation part identifiers.</p>"""
    warnings: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>A list of warning messages reported during import of documentation parts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentationPartIds:
    out: DocumentationPartIds = {}  # type: ignore[typeddict-item]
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
