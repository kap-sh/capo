"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationUpdate``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import SerializationError
from capo_agent_registry_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_visibility_configuration_delete
    import capo_agent_registry_control.types.record_visibility_configuration_put


class RecordVisibilityConfigurationUpdatePutMember(TypedDict, closed=True):
    put: "capo_agent_registry_control.types.record_visibility_configuration_put.RecordVisibilityConfigurationPut"


class RecordVisibilityConfigurationUpdateDeleteMember(TypedDict, closed=True):
    delete: "capo_agent_registry_control.types.record_visibility_configuration_delete.RecordVisibilityConfigurationDelete"


RecordVisibilityConfigurationUpdate: TypeAlias = (
    RecordVisibilityConfigurationUpdatePutMember
    | RecordVisibilityConfigurationUpdateDeleteMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: RecordVisibilityConfigurationUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RecordVisibilityConfigurationUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "put" in value:
        import capo_agent_registry_control.types.record_visibility_configuration_put

        return {
            "put": capo_agent_registry_control.types.record_visibility_configuration_put.serialize_json(
                value["put"]
            )
        }
    elif "delete" in value:
        import capo_agent_registry_control.types.record_visibility_configuration_delete

        return {
            "delete": capo_agent_registry_control.types.record_visibility_configuration_delete.serialize_json(
                value["delete"]
            )
        }
    else:
        raise SerializationError(
            "RecordVisibilityConfigurationUpdate: no variant present"
        )


def redact_sensitive(value: RecordVisibilityConfigurationUpdate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "put" in value:
        import capo_agent_registry_control.types.record_visibility_configuration_put

        out["put"] = (
            capo_agent_registry_control.types.record_visibility_configuration_put.redact_sensitive(
                value["put"]
            )
        )
    return out
