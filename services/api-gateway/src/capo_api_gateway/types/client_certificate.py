"""Generated from Smithy shape ``com.amazonaws.apigateway#ClientCertificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.string
    import capo_api_gateway.types.timestamp


class ClientCertificate(TypedDict, closed=True):
    client_certificate_id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The identifier of the client certificate.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of the client certificate.</p>"""
    pem_encoded_certificate: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The PEM-encoded public key of the client certificate, which can be used to configure certificate authentication in the integration endpoint .</p>"""
    created_date: NotRequired["capo_api_gateway.types.timestamp.Timestamp"]
    """<p>The timestamp when the client certificate was created.</p>"""
    expiration_date: NotRequired["capo_api_gateway.types.timestamp.Timestamp"]
    """<p>The timestamp when the client certificate will expire.</p>"""
    tags: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClientCertificate:
    out: ClientCertificate = {}  # type: ignore[typeddict-item]
    if data.get("clientCertificateId") is not None:
        out["client_certificate_id"] = data["clientCertificateId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("pemEncodedCertificate") is not None:
        out["pem_encoded_certificate"] = data["pemEncodedCertificate"]
    if data.get("createdDate") is not None:
        import capo_api_gateway.types.timestamp

        out["created_date"] = capo_api_gateway.types.timestamp._deserialize_json(
            data["createdDate"]
        )
    if data.get("expirationDate") is not None:
        import capo_api_gateway.types.timestamp

        out["expiration_date"] = capo_api_gateway.types.timestamp._deserialize_json(
            data["expirationDate"]
        )
    if data.get("tags") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["tags"] = capo_api_gateway.types.map_of_string_to_string._deserialize_json(
            data["tags"]
        )
    return out
