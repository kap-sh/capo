"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteApiMappingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteApiMappingRequest(TypedDict, closed=True):
    api_mapping_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API mapping identifier.</p>"""
    domain_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The domain name.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteApiMappingRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteApiMappingRequest:
    out: DeleteApiMappingRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApiMappingId") is not None:
        out["api_mapping_id"] = data["ApiMappingId"]
    else:
        out["api_mapping_id"] = ""
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    return out
