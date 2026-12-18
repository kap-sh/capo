"""Generated from Smithy shape ``com.amazonaws.codecatalyst#StartDevEnvironmentSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codecatalyst.errors import DeserializationError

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
def serialize_json(value: StartDevEnvironmentSessionRequest) -> dict:
    out: dict = {}
    import capo_codecatalyst.types.dev_environment_session_configuration

    out["sessionConfiguration"] = (
        capo_codecatalyst.types.dev_environment_session_configuration.serialize_json(
            value["session_configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> StartDevEnvironmentSessionRequest:
    out: StartDevEnvironmentSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("spaceName") is not None:
        out["space_name"] = data["spaceName"]
    else:
        out["space_name"] = ""
    if data.get("projectName") is not None:
        out["project_name"] = data["projectName"]
    else:
        out["project_name"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("sessionConfiguration") is not None:
        import capo_codecatalyst.types.dev_environment_session_configuration

        out["session_configuration"] = (
            capo_codecatalyst.types.dev_environment_session_configuration.deserialize_json(
                data["sessionConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "StartDevEnvironmentSessionRequest.session_configuration required"
        )
    return out
