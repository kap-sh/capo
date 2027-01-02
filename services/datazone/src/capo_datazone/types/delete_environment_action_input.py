"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteEnvironmentActionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_id


class DeleteEnvironmentActionInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which an environment action is deleted.</p>"""
    environment_identifier: "capo_datazone.types.environment_id.EnvironmentId"
    """<p>The ID of the environment where an environment action is deleted.</p>"""
    identifier: "str"
    """<p>The ID of the environment action that is deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEnvironmentActionInput) -> dict:
    out: dict = {}
    return out
