"""Generated from Smithy shape ``com.amazonaws.connectcases#SlaInputContent``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.sla_input_configuration


class SlaInputContentSlaInputConfigurationMember(TypedDict, closed=True):
    slaInputConfiguration: (
        "capo_connectcases.types.sla_input_configuration.SlaInputConfiguration"
    )


SlaInputContent: TypeAlias = (
    SlaInputContentSlaInputConfigurationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SlaInputContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SlaInputContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "slaInputConfiguration" in value:
        import capo_connectcases.types.sla_input_configuration

        return {
            "slaInputConfiguration": capo_connectcases.types.sla_input_configuration._serialize_json(
                value["slaInputConfiguration"]
            )
        }
    else:
        raise SerializationError("SlaInputContent: no variant present")


def _redact_sensitive(value: SlaInputContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "slaInputConfiguration" in value:
        import capo_connectcases.types.sla_input_configuration

        out["slaInputConfiguration"] = (
            capo_connectcases.types.sla_input_configuration._redact_sensitive(
                value["slaInputConfiguration"]
            )
        )
    return out
