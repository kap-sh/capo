"""Generated from Smithy shape ``com.amazonaws.dataexchange#ApiGatewayApiAsset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__string
    import capo_dataexchange.types.api_description
    import capo_dataexchange.types.protocol_type
    import capo_dataexchange.types.timestamp


class ApiGatewayApiAsset(TypedDict, closed=True):
    api_description: NotRequired[
        "capo_dataexchange.types.api_description.ApiDescription"
    ]
    """<p>The API description of the API asset.</p>"""
    api_endpoint: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The API endpoint of the API asset.</p>"""
    api_id: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The unique identifier of the API asset.</p>"""
    api_key: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The API key of the API asset.</p>"""
    api_name: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The API name of the API asset.</p>"""
    api_specification_download_url: NotRequired[
        "capo_dataexchange.types.__string.__string"
    ]
    """<p>The download URL of the API specification of the API asset.</p>"""
    api_specification_download_url_expires_at: NotRequired[
        "capo_dataexchange.types.timestamp.Timestamp"
    ]
    """<p>The date and time that the upload URL expires, in ISO 8601 format.</p>"""
    protocol_type: NotRequired["capo_dataexchange.types.protocol_type.ProtocolType"]
    """<p>The protocol type of the API asset.</p>"""
    stage: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The stage of the API asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiGatewayApiAsset:
    out: ApiGatewayApiAsset = {}  # type: ignore[typeddict-item]
    if data.get("ApiDescription") is not None:
        out["api_description"] = data["ApiDescription"]
    if data.get("ApiEndpoint") is not None:
        out["api_endpoint"] = data["ApiEndpoint"]
    if data.get("ApiId") is not None:
        out["api_id"] = data["ApiId"]
    if data.get("ApiKey") is not None:
        out["api_key"] = data["ApiKey"]
    if data.get("ApiName") is not None:
        out["api_name"] = data["ApiName"]
    if data.get("ApiSpecificationDownloadUrl") is not None:
        out["api_specification_download_url"] = data["ApiSpecificationDownloadUrl"]
    if data.get("ApiSpecificationDownloadUrlExpiresAt") is not None:
        import capo_dataexchange.types.timestamp

        out["api_specification_download_url_expires_at"] = (
            capo_dataexchange.types.timestamp._deserialize_json(
                data["ApiSpecificationDownloadUrlExpiresAt"]
            )
        )
    if data.get("ProtocolType") is not None:
        out["protocol_type"] = data["ProtocolType"]
    if data.get("Stage") is not None:
        out["stage"] = data["Stage"]
    return out
