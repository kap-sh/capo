"""Generated from Smithy shape ``com.amazonaws.qconnect#ContextDataDestinationConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.context_data_destination_key


class ContextDataDestinationConfiguration(TypedDict, closed=True):
    key: "capo_qconnect.types.context_data_destination_key.ContextDataDestinationKey"
    """The SessionData system-variable name this context is written under."""


# --- restJson1 ser/de ---
def _serialize_json(value: ContextDataDestinationConfiguration) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    return out


def _deserialize_json(data: dict) -> ContextDataDestinationConfiguration:
    out: ContextDataDestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    return out


def _redact_sensitive(value: ContextDataDestinationConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "key" in value:
        out["key"] = "*** Sensitive Data Redacted ***"
    return out
