"""Generated from Smithy shape ``com.amazonaws.connectcases#SlaContent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_connectcases.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connectcases.types.sla_configuration


class SlaContent(TypedDict, closed=True):
    sla_configuration: "capo_connectcases.types.sla_configuration.SlaConfiguration"
    """<p>Represents an SLA configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SlaContent:
    out: SlaContent = {}  # type: ignore[typeddict-item]
    if data.get("slaConfiguration") is not None:
        import capo_connectcases.types.sla_configuration

        out["sla_configuration"] = (
            capo_connectcases.types.sla_configuration._deserialize_json(
                data["slaConfiguration"]
            )
        )
    else:
        raise DeserializationError("SlaContent.sla_configuration required")
    return out


def _redact_sensitive(value: SlaContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sla_configuration" in value:
        import capo_connectcases.types.sla_configuration

        out["sla_configuration"] = (
            capo_connectcases.types.sla_configuration._redact_sensitive(
                value["sla_configuration"]
            )
        )
    return out
