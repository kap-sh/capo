"""Generated from Smithy shape ``com.amazonaws.continuum#GetIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.integration_id


class GetIntegrationInput(TypedDict, closed=True):
    integration_id: "capo_continuum.types.integration_id.IntegrationId"
    """<p>The identifier of the integration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetIntegrationInput) -> dict:
    out: dict = {}
    return out
