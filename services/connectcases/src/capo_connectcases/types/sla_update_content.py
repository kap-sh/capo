"""Generated from Smithy shape ``com.amazonaws.connectcases#SlaUpdateContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.sla_update_configuration


class SlaUpdateContentSlaUpdateConfigurationMember(TypedDict, closed=True):
    slaUpdateConfiguration: (
        "capo_connectcases.types.sla_update_configuration.SlaUpdateConfiguration"
    )


SlaUpdateContent: TypeAlias = (
    SlaUpdateContentSlaUpdateConfigurationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SlaUpdateContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SlaUpdateContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "slaUpdateConfiguration" in value:
        import capo_connectcases.types.sla_update_configuration

        return {
            "slaUpdateConfiguration": capo_connectcases.types.sla_update_configuration._serialize_json(
                value["slaUpdateConfiguration"]
            )
        }
    else:
        raise SerializationError("SlaUpdateContent: no variant present")
