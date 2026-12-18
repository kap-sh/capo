"""Generated from Smithy shape ``com.amazonaws.apigateway#GetDocumentationPartsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.documentation_part_type
    import capo_api_gateway.types.location_status_type
    import capo_api_gateway.types.nullable_integer
    import capo_api_gateway.types.string


class GetDocumentationPartsRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    type: NotRequired[
        "capo_api_gateway.types.documentation_part_type.DocumentationPartType"
    ]
    """<p>The type of API entities of the to-be-retrieved documentation parts. </p>"""
    name_query: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The name of API entities of the to-be-retrieved documentation parts.</p>"""
    path: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The path of API entities of the to-be-retrieved documentation parts.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""
    limit: NotRequired["capo_api_gateway.types.nullable_integer.NullableInteger"]
    """<p>The maximum number of returned results per page. The default value is 25 and the maximum value is 500.</p>"""
    location_status: NotRequired[
        "capo_api_gateway.types.location_status_type.LocationStatusType"
    ]
    """<p>The status of the API documentation parts to retrieve. Valid values are <code>DOCUMENTED</code> for retrieving DocumentationPart resources with content and <code>UNDOCUMENTED</code> for DocumentationPart resources without content.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDocumentationPartsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDocumentationPartsRequest:
    out: GetDocumentationPartsRequest = {}  # type: ignore[typeddict-item]
    if data.get("restApiId") is not None:
        out["rest_api_id"] = data["restApiId"]
    else:
        out["rest_api_id"] = ""
    if data.get("type") is not None:
        import capo_api_gateway.types.documentation_part_type

        out["type"] = capo_api_gateway.types.documentation_part_type.deserialize_json(
            data["type"]
        )
    if data.get("nameQuery") is not None:
        out["name_query"] = data["nameQuery"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("position") is not None:
        out["position"] = data["position"]
    if data.get("limit") is not None:
        out["limit"] = data["limit"]
    if data.get("locationStatus") is not None:
        import capo_api_gateway.types.location_status_type

        out["location_status"] = (
            capo_api_gateway.types.location_status_type.deserialize_json(
                data["locationStatus"]
            )
        )
    return out
