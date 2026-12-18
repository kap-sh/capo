"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteDomainNameRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteDomainNameRequest(TypedDict, closed=True):
    domain_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The domain name.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDomainNameRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDomainNameRequest:
    out: DeleteDomainNameRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    return out
