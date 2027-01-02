"""Generated from Smithy shape ``com.amazonaws.qconnect#ContextConfigurationEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_qconnect.types.data_configuration
    import capo_qconnect.types.destination_configuration


class ContextConfigurationEntry(TypedDict, closed=True):
    destination_configuration: (
        "capo_qconnect.types.destination_configuration.DestinationConfiguration"
    )
    """<p>The destination that this hydrated context is written to.</p>"""
    data_configuration: "capo_qconnect.types.data_configuration.DataConfiguration"
    """<p>The timing and the fulfillment method for this context source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContextConfigurationEntry) -> dict:
    out: dict = {}
    import capo_qconnect.types.destination_configuration

    out["destinationConfiguration"] = (
        capo_qconnect.types.destination_configuration._serialize_json(
            value["destination_configuration"]
        )
    )
    import capo_qconnect.types.data_configuration

    out["dataConfiguration"] = capo_qconnect.types.data_configuration._serialize_json(
        value["data_configuration"]
    )
    return out


def _deserialize_json(data: dict) -> ContextConfigurationEntry:
    out: ContextConfigurationEntry = {}  # type: ignore[typeddict-item]
    if data.get("destinationConfiguration") is not None:
        import capo_qconnect.types.destination_configuration

        out["destination_configuration"] = (
            capo_qconnect.types.destination_configuration._deserialize_json(
                data["destinationConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "ContextConfigurationEntry.destination_configuration required"
        )
    if data.get("dataConfiguration") is not None:
        import capo_qconnect.types.data_configuration

        out["data_configuration"] = (
            capo_qconnect.types.data_configuration._deserialize_json(
                data["dataConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "ContextConfigurationEntry.data_configuration required"
        )
    return out


def _redact_sensitive(value: ContextConfigurationEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "destination_configuration" in value:
        import capo_qconnect.types.destination_configuration

        out["destination_configuration"] = (
            capo_qconnect.types.destination_configuration._redact_sensitive(
                value["destination_configuration"]
            )
        )
    return out
