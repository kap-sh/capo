"""Generated from Smithy shape ``com.amazonaws.qconnect#DestinationConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.destination_type
    import capo_qconnect.types.destination_type_configuration


class DestinationConfiguration(TypedDict, closed=True):
    destination_type: "capo_qconnect.types.destination_type.DestinationType"
    """<p>The type of destination that the hydrated context is written to.</p>"""
    destination: "capo_qconnect.types.destination_type_configuration.DestinationTypeConfiguration"
    """<p>The destination that the hydrated context is written to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationConfiguration) -> dict:
    out: dict = {}
    out["destinationType"] = value["destination_type"]
    import capo_qconnect.types.destination_type_configuration

    out["destination"] = (
        capo_qconnect.types.destination_type_configuration._serialize_json(
            value["destination"]
        )
    )
    return out


def _deserialize_json(data: dict) -> DestinationConfiguration:
    out: DestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("destinationType") is not None:
        out["destination_type"] = data["destinationType"]
    else:
        out["destination_type"] = ""
    if data.get("destination") is not None:
        import capo_qconnect.types.destination_type_configuration

        out["destination"] = (
            capo_qconnect.types.destination_type_configuration._deserialize_json(
                data["destination"]
            )
        )
    else:
        out["destination"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: DestinationConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "destination" in value:
        import capo_qconnect.types.destination_type_configuration

        out["destination"] = (
            capo_qconnect.types.destination_type_configuration._redact_sensitive(
                value["destination"]
            )
        )
    return out
