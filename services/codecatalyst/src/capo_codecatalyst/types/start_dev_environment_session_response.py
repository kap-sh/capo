"""Generated from Smithy shape ``com.amazonaws.codecatalyst#StartDevEnvironmentSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_codecatalyst.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codecatalyst.types.dev_environment_access_details
    import capo_codecatalyst.types.name_string
    import capo_codecatalyst.types.uuid


class StartDevEnvironmentSessionResponse(TypedDict, closed=True):
    access_details: "capo_codecatalyst.types.dev_environment_access_details.DevEnvironmentAccessDetails"
    session_id: NotRequired["str"]
    """<p>The system-generated unique ID of the Dev Environment session.</p>"""
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    project_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the project in the space.</p>"""
    id: "capo_codecatalyst.types.uuid.Uuid"
    """<p>The system-generated unique ID of the Dev Environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDevEnvironmentSessionResponse:
    out: StartDevEnvironmentSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessDetails") is not None:
        import capo_codecatalyst.types.dev_environment_access_details

        out["access_details"] = (
            capo_codecatalyst.types.dev_environment_access_details._deserialize_json(
                data["accessDetails"]
            )
        )
    else:
        raise DeserializationError(
            "StartDevEnvironmentSessionResponse.access_details required"
        )
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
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
    return out


def _redact_sensitive(value: StartDevEnvironmentSessionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_details" in value:
        out["access_details"] = "*** Sensitive Data Redacted ***"
    return out
