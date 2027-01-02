"""Generated from Smithy shape ``com.amazonaws.apigateway#DocumentationVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string
    import capo_api_gateway.types.timestamp


class DocumentationVersion(TypedDict, closed=True):
    version: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The version identifier of the API documentation snapshot.</p>"""
    created_date: NotRequired["capo_api_gateway.types.timestamp.Timestamp"]
    """<p>The date when the API documentation snapshot is created.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of the API documentation snapshot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentationVersion:
    out: DocumentationVersion = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("createdDate") is not None:
        import capo_api_gateway.types.timestamp

        out["created_date"] = capo_api_gateway.types.timestamp._deserialize_json(
            data["createdDate"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
