"""Generated from Smithy shape ``com.amazonaws.continuum#GetCodeFindingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.finding_id


class GetCodeFindingInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    finding_id: "capo_continuum.types.finding_id.FindingId"
    """<p>The identifier of the finding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCodeFindingInput) -> dict:
    out: dict = {}
    return out
