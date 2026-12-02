"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#PendingRecordVisibilityConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_visibility_configuration_change
    import capo_agent_registry_control.types.record_visibility_configuration_document


class PendingRecordVisibilityConfiguration(TypedDict, closed=True):
    change: "capo_agent_registry_control.types.record_visibility_configuration_change.RecordVisibilityConfigurationChange"
    """<p>The type of change.</p>"""
    document: NotRequired[
        "capo_agent_registry_control.types.record_visibility_configuration_document.RecordVisibilityConfigurationDocument"
    ]
    """<p>The configuration document to apply, as a stringified JSON object. Present only for a <code>PUT</code> change.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PendingRecordVisibilityConfiguration) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.record_visibility_configuration_change

    out["change"] = (
        capo_agent_registry_control.types.record_visibility_configuration_change.serialize_json(
            value["change"]
        )
    )
    if "document" in value:
        out["document"] = value["document"]
    return out


def deserialize_json(data: dict) -> PendingRecordVisibilityConfiguration:
    out: PendingRecordVisibilityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("change") is not None:
        import capo_agent_registry_control.types.record_visibility_configuration_change

        out["change"] = (
            capo_agent_registry_control.types.record_visibility_configuration_change.deserialize_json(
                data["change"]
            )
        )
    else:
        import typing

        out["change"] = typing.cast(
            "capo_agent_registry_control.types.record_visibility_configuration_change.RecordVisibilityConfigurationChange",
            "",
        )
    if data.get("document") is not None:
        out["document"] = data["document"]
    return out


def redact_sensitive(value: PendingRecordVisibilityConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "document" in value:
        out["document"] = "*** Sensitive Data Redacted ***"
    return out
