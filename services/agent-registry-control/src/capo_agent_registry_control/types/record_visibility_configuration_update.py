"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationUpdate``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import DeserializationError, SerializationError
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


def deserialize_json(data: dict) -> RecordVisibilityConfigurationUpdate:
    if data.get("put") is not None:
        import capo_agent_registry_control.types.record_visibility_configuration_put

        return {
            "put": capo_agent_registry_control.types.record_visibility_configuration_put.deserialize_json(
                data["put"]
            )
        }
    elif data.get("delete") is not None:
        import capo_agent_registry_control.types.record_visibility_configuration_delete

        return {
            "delete": capo_agent_registry_control.types.record_visibility_configuration_delete.deserialize_json(
                data["delete"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RecordVisibilityConfigurationUpdate: no recognized variant key"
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
