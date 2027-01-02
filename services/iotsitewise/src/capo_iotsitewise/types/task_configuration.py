"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TaskConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError, SerializationError
from capo_iotsitewise.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iotsitewise.types.container_task_configuration


class TaskConfigurationContainerTaskConfigurationMember(TypedDict, closed=True):
    containerTaskConfiguration: (
        "capo_iotsitewise.types.container_task_configuration.ContainerTaskConfiguration"
    )


TaskConfiguration: TypeAlias = (
    TaskConfigurationContainerTaskConfigurationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TaskConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TaskConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "containerTaskConfiguration" in value:
        import capo_iotsitewise.types.container_task_configuration

        return {
            "containerTaskConfiguration": capo_iotsitewise.types.container_task_configuration._serialize_json(
                value["containerTaskConfiguration"]
            )
        }
    else:
        raise SerializationError("TaskConfiguration: no variant present")


def _deserialize_json(data: dict) -> TaskConfiguration:
    if data.get("containerTaskConfiguration") is not None:
        import capo_iotsitewise.types.container_task_configuration

        return {
            "containerTaskConfiguration": capo_iotsitewise.types.container_task_configuration._deserialize_json(
                data["containerTaskConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TaskConfiguration: no recognized variant key")


def _redact_sensitive(value: TaskConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "containerTaskConfiguration" in value:
        import capo_iotsitewise.types.container_task_configuration

        out["containerTaskConfiguration"] = (
            capo_iotsitewise.types.container_task_configuration._redact_sensitive(
                value["containerTaskConfiguration"]
            )
        )
    return out
