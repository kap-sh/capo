"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CurrentRecordVisibilityConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_visibility_configuration_document
    import capo_agent_registry_control.types.record_visibility_configuration_revision


class CurrentRecordVisibilityConfiguration(TypedDict, closed=True):
    document: "capo_agent_registry_control.types.record_visibility_configuration_document.RecordVisibilityConfigurationDocument"
    """<p>The configuration document, as a stringified JSON object.</p>"""
    revision: "capo_agent_registry_control.types.record_visibility_configuration_revision.RecordVisibilityConfigurationRevision"
    """<p>The revision of the configuration. Pass it as <code>revision</code> in a <code>put</code> or <code>delete</code> to apply the change only if the configuration hasn't changed since you read it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CurrentRecordVisibilityConfiguration) -> dict:
    out: dict = {}
    out["document"] = value["document"]
    out["revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> CurrentRecordVisibilityConfiguration:
    out: CurrentRecordVisibilityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("document") is not None:
        out["document"] = data["document"]
    else:
        out["document"] = ""
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = ""
    return out


def redact_sensitive(value: CurrentRecordVisibilityConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "document" in value:
        out["document"] = "*** Sensitive Data Redacted ***"
    return out
