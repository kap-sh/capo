"""Generated from Smithy shape ``com.amazonaws.apigateway#GetDocumentationVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class GetDocumentationVersionRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    documentation_version: "capo_api_gateway.types.string.String"
    """<p>The version identifier of the to-be-retrieved documentation snapshot.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDocumentationVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDocumentationVersionRequest:
    out: GetDocumentationVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("restApiId") is not None:
        out["rest_api_id"] = data["restApiId"]
    else:
        out["rest_api_id"] = ""
    if data.get("documentationVersion") is not None:
        out["documentation_version"] = data["documentationVersion"]
    else:
        out["documentation_version"] = ""
    return out
