"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationState``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.current_record_visibility_configuration
    import capo_agent_registry_control.types.pending_record_visibility_configuration


class RecordVisibilityConfigurationState(TypedDict, closed=True):
    current: NotRequired[
        "capo_agent_registry_control.types.current_record_visibility_configuration.CurrentRecordVisibilityConfiguration"
    ]
    """<p>The configuration in force. Absent when the registry has no configuration.</p>"""
    pending: NotRequired[
        "capo_agent_registry_control.types.pending_record_visibility_configuration.PendingRecordVisibilityConfiguration"
    ]
    """<p>The change that hasn't taken effect yet. While the registry is <code>UPDATE_FAILED</code> with this change pending, an <code>UpdateRegistry</code> request without <code>recordVisibilityConfiguration</code> fails with a <code>ConflictException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RecordVisibilityConfigurationState) -> dict:
    out: dict = {}
    if "current" in value:
        import capo_agent_registry_control.types.current_record_visibility_configuration

        out["current"] = (
            capo_agent_registry_control.types.current_record_visibility_configuration.serialize_json(
                value["current"]
            )
        )
    if "pending" in value:
        import capo_agent_registry_control.types.pending_record_visibility_configuration

        out["pending"] = (
            capo_agent_registry_control.types.pending_record_visibility_configuration.serialize_json(
                value["pending"]
            )
        )
    return out


def deserialize_json(data: dict) -> RecordVisibilityConfigurationState:
    out: RecordVisibilityConfigurationState = {}  # type: ignore[typeddict-item]
    if data.get("current") is not None:
        import capo_agent_registry_control.types.current_record_visibility_configuration

        out["current"] = (
            capo_agent_registry_control.types.current_record_visibility_configuration.deserialize_json(
                data["current"]
            )
        )
    if data.get("pending") is not None:
        import capo_agent_registry_control.types.pending_record_visibility_configuration

        out["pending"] = (
            capo_agent_registry_control.types.pending_record_visibility_configuration.deserialize_json(
                data["pending"]
            )
        )
    return out


def redact_sensitive(value: RecordVisibilityConfigurationState) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "current" in value:
        import capo_agent_registry_control.types.current_record_visibility_configuration

        out["current"] = (
            capo_agent_registry_control.types.current_record_visibility_configuration.redact_sensitive(
                value["current"]
            )
        )
    if "pending" in value:
        import capo_agent_registry_control.types.pending_record_visibility_configuration

        out["pending"] = (
            capo_agent_registry_control.types.pending_record_visibility_configuration.redact_sensitive(
                value["pending"]
            )
        )
    return out
