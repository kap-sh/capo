"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#DeleteApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.application_id
    import capo_migration_hub_refactor_spaces.types.environment_id


class DeleteApplicationRequest(TypedDict, closed=True):
    environment_identifier: (
        "capo_migration_hub_refactor_spaces.types.environment_id.EnvironmentId"
    )
    """<p>The ID of the environment. </p>"""
    application_identifier: (
        "capo_migration_hub_refactor_spaces.types.application_id.ApplicationId"
    )
    """<p>The ID of the application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteApplicationRequest) -> dict:
    out: dict = {}
    return out
