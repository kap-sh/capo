"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DisablePortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DisablePortalRequest(TypedDict, closed=True):
    portal_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisablePortalRequest) -> dict:
    out: dict = {}
    return out
