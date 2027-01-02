"""Generated from Smithy shape ``com.amazonaws.datazone#GetEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_id


class GetEnvironmentInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain where the environment exists.</p>"""
    identifier: "capo_datazone.types.environment_id.EnvironmentId"
    """<p>The ID of the Amazon DataZone environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnvironmentInput) -> dict:
    out: dict = {}
    return out
