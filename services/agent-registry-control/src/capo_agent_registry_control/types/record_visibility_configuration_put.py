"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationPut``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_visibility_configuration_document
    import capo_agent_registry_control.types.record_visibility_configuration_revision


class RecordVisibilityConfigurationPut(TypedDict, closed=True):
    document: "capo_agent_registry_control.types.record_visibility_configuration_document.RecordVisibilityConfigurationDocument"
    """<p>The configuration document, as a stringified JSON object.</p>"""
    revision: NotRequired[
        "capo_agent_registry_control.types.record_visibility_configuration_revision.RecordVisibilityConfigurationRevision"
    ]
    """<p>The <code>recordVisibilityConfigurationState.current.revision</code> value from your last read of the registry, or <code>NO_CONFIG</code> to put the configuration only if the registry has none. If the precondition isn't met, the request fails with a <code>ConflictException</code>. Omit the revision to put the configuration unconditionally.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RecordVisibilityConfigurationPut) -> dict:
    out: dict = {}
    out["document"] = value["document"]
    if "revision" in value:
        out["revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> RecordVisibilityConfigurationPut:
    out: RecordVisibilityConfigurationPut = {}  # type: ignore[typeddict-item]
    if data.get("document") is not None:
        out["document"] = data["document"]
    else:
        out["document"] = ""
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out


def redact_sensitive(value: RecordVisibilityConfigurationPut) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "document" in value:
        out["document"] = "*** Sensitive Data Redacted ***"
    return out
