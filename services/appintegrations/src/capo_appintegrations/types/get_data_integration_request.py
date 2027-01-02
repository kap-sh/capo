"""Generated from Smithy shape ``com.amazonaws.appintegrations#GetDataIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.identifier


class GetDataIntegrationRequest(TypedDict, closed=True):
    identifier: "capo_appintegrations.types.identifier.Identifier"
    """<p>A unique identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataIntegrationRequest) -> dict:
    out: dict = {}
    return out
