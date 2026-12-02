"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationDelete``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_visibility_configuration_revision


class RecordVisibilityConfigurationDelete(TypedDict, closed=True):
    revision: NotRequired[
        "capo_agent_registry_control.types.record_visibility_configuration_revision.RecordVisibilityConfigurationRevision"
    ]
    """<p>The <code>recordVisibilityConfigurationState.current.revision</code> value from your last read of the registry. If it doesn't match the configuration in force, the request fails with a <code>ConflictException</code>. <code>NO_CONFIG</code> on a delete fails with a <code>ValidationException</code>. Omit the revision to remove the configuration unconditionally.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RecordVisibilityConfigurationDelete) -> dict:
    out: dict = {}
    if "revision" in value:
        out["revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> RecordVisibilityConfigurationDelete:
    out: RecordVisibilityConfigurationDelete = {}  # type: ignore[typeddict-item]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out
