"""Generated from Smithy shape ``com.amazonaws.datazone#GetEnvironmentBlueprintInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_blueprint_id


class GetEnvironmentBlueprintInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the domain in which this blueprint exists.</p>"""
    identifier: "capo_datazone.types.environment_blueprint_id.EnvironmentBlueprintId"
    """<p>The ID of this Amazon DataZone blueprint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnvironmentBlueprintInput) -> dict:
    out: dict = {}
    return out
