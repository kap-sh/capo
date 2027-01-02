"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteDomainNameRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteDomainNameRequest(TypedDict, closed=True):
    domain_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The domain name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDomainNameRequest) -> dict:
    out: dict = {}
    return out
