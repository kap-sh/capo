"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfClientCertificate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.client_certificate

ListOfClientCertificate: TypeAlias = list[
    "capo_api_gateway.types.client_certificate.ClientCertificate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfClientCertificate:
    import capo_api_gateway.types.client_certificate

    out: ListOfClientCertificate = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.client_certificate._deserialize_json(item))
    return out
