"""Generated from Smithy shape ``com.amazonaws.pipes#EcsContainerOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pipes.types.ecs_environment_file_list
    import capo_pipes.types.ecs_environment_variable_list
    import capo_pipes.types.ecs_resource_requirements_list
    import capo_pipes.types.string
    import capo_pipes.types.string_list


class EcsContainerOverride(TypedDict, closed=True):
    command: NotRequired["capo_pipes.types.string_list.StringList"]
    """<p>The command to send to the container that overrides the default command from the Docker image or the task definition. You must also specify a container name.</p>"""
    cpu: NotRequired["int"]
    """<p>The number of <code>cpu</code> units reserved for the container, instead of the default value from the task definition. You must also specify a container name.</p>"""
    environment: NotRequired[
        "capo_pipes.types.ecs_environment_variable_list.EcsEnvironmentVariableList"
    ]
    """<p>The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the task definition. You must also specify a container name.</p>"""
    environment_files: NotRequired[
        "capo_pipes.types.ecs_environment_file_list.EcsEnvironmentFileList"
    ]
    """<p>A list of files containing the environment variables to pass to a container, instead of the value from the container definition.</p>"""
    memory: NotRequired["int"]
    """<p>The hard limit (in MiB) of memory to present to the container, instead of the default value from the task definition. If your container attempts to exceed the memory specified here, the container is killed. You must also specify a container name.</p>"""
    memory_reservation: NotRequired["int"]
    """<p>The soft limit (in MiB) of memory to reserve for the container, instead of the default value from the task definition. You must also specify a container name.</p>"""
    name: NotRequired["capo_pipes.types.string.String"]
    """<p>The name of the container that receives the override. This parameter is required if any override is specified.</p>"""
    resource_requirements: NotRequired[
        "capo_pipes.types.ecs_resource_requirements_list.EcsResourceRequirementsList"
    ]
    """<p>The type and amount of a resource to assign to a container, instead of the default value from the task definition. The only supported resource is a GPU.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EcsContainerOverride) -> dict:
    out: dict = {}
    if "command" in value:
        import capo_pipes.types.string_list

        out["Command"] = capo_pipes.types.string_list._serialize_json(value["command"])
    if "cpu" in value:
        out["Cpu"] = value["cpu"]
    if "environment" in value:
        import capo_pipes.types.ecs_environment_variable_list

        out["Environment"] = (
            capo_pipes.types.ecs_environment_variable_list._serialize_json(
                value["environment"]
            )
        )
    if "environment_files" in value:
        import capo_pipes.types.ecs_environment_file_list

        out["EnvironmentFiles"] = (
            capo_pipes.types.ecs_environment_file_list._serialize_json(
                value["environment_files"]
            )
        )
    if "memory" in value:
        out["Memory"] = value["memory"]
    if "memory_reservation" in value:
        out["MemoryReservation"] = value["memory_reservation"]
    if "name" in value:
        out["Name"] = value["name"]
    if "resource_requirements" in value:
        import capo_pipes.types.ecs_resource_requirements_list

        out["ResourceRequirements"] = (
            capo_pipes.types.ecs_resource_requirements_list._serialize_json(
                value["resource_requirements"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EcsContainerOverride:
    out: EcsContainerOverride = {}  # type: ignore[typeddict-item]
    if data.get("Command") is not None:
        import capo_pipes.types.string_list

        out["command"] = capo_pipes.types.string_list._deserialize_json(data["Command"])
    if data.get("Cpu") is not None:
        out["cpu"] = data["Cpu"]
    if data.get("Environment") is not None:
        import capo_pipes.types.ecs_environment_variable_list

        out["environment"] = (
            capo_pipes.types.ecs_environment_variable_list._deserialize_json(
                data["Environment"]
            )
        )
    if data.get("EnvironmentFiles") is not None:
        import capo_pipes.types.ecs_environment_file_list

        out["environment_files"] = (
            capo_pipes.types.ecs_environment_file_list._deserialize_json(
                data["EnvironmentFiles"]
            )
        )
    if data.get("Memory") is not None:
        out["memory"] = data["Memory"]
    if data.get("MemoryReservation") is not None:
        out["memory_reservation"] = data["MemoryReservation"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ResourceRequirements") is not None:
        import capo_pipes.types.ecs_resource_requirements_list

        out["resource_requirements"] = (
            capo_pipes.types.ecs_resource_requirements_list._deserialize_json(
                data["ResourceRequirements"]
            )
        )
    return out
