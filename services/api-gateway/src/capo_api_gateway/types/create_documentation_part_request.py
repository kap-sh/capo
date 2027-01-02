"""Generated from Smithy shape ``com.amazonaws.apigateway#CreateDocumentationPartRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.documentation_part_location
    import capo_api_gateway.types.string


class CreateDocumentationPartRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    location: (
        "capo_api_gateway.types.documentation_part_location.DocumentationPartLocation"
    )
    """<p>The location of the targeted API entity of the to-be-created documentation part.</p>"""
    properties: "capo_api_gateway.types.string.String"
    """<p>The new documentation content map of the targeted API entity. Enclosed key-value pairs are API-specific, but only OpenAPI-compliant key-value pairs can be exported and, hence, published.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDocumentationPartRequest) -> dict:
    out: dict = {}
    import capo_api_gateway.types.documentation_part_location

    out["location"] = (
        capo_api_gateway.types.documentation_part_location._serialize_json(
            value["location"]
        )
    )
    out["properties"] = value["properties"]
    return out
