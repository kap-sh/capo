"""Generated from Smithy shape ``com.amazonaws.codecatalyst#StartDevEnvironmentSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.dev_environment_session_configuration
    import capo_codecatalyst.types.name_string
    import capo_codecatalyst.types.uuid


class StartDevEnvironmentSessionRequest(TypedDict, closed=True):
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    project_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the project in the space.</p>"""
    id: "capo_codecatalyst.types.uuid.Uuid"
    """<p>The system-generated unique ID of the Dev Environment.</p>"""
    session_configuration: "capo_codecatalyst.types.dev_environment_session_configuration.DevEnvironmentSessionConfiguration"


# --- restJson1 ser/de ---
def _serialize_json(value: StartDevEnvironmentSessionRequest) -> dict:
    out: dict = {}
    import capo_codecatalyst.types.dev_environment_session_configuration

    out["sessionConfiguration"] = (
        capo_codecatalyst.types.dev_environment_session_configuration._serialize_json(
            value["session_configuration"]
        )
    )
    return out
