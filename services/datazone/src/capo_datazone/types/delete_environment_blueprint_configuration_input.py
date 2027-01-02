"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteEnvironmentBlueprintConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_blueprint_id


class DeleteEnvironmentBlueprintConfigurationInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the blueprint configuration is deleted.</p>"""
    environment_blueprint_identifier: (
        "capo_datazone.types.environment_blueprint_id.EnvironmentBlueprintId"
    )
    """<p>The ID of the blueprint the configuration of which is deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEnvironmentBlueprintConfigurationInput) -> dict:
    out: dict = {}
    return out
