"""Generated from Smithy shape ``com.amazonaws.amp#UpdateWorkspaceConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amp.types.workspace_configuration_status


class UpdateWorkspaceConfigurationResponse(TypedDict, closed=True):
    status: "capo_amp.types.workspace_configuration_status.WorkspaceConfigurationStatus"
    """<p>The status of the workspace configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateWorkspaceConfigurationResponse:
    out: UpdateWorkspaceConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_amp.types.workspace_configuration_status

        out["status"] = capo_amp.types.workspace_configuration_status._deserialize_json(
            data["status"]
        )
    else:
        raise DeserializationError(
            "UpdateWorkspaceConfigurationResponse.status required"
        )
    return out
