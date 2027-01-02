"""Generated from Smithy shape ``com.amazonaws.ecs#DockerVolumeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_boolean
    import capo_ecs.types.scope
    import capo_ecs.types.string
    import capo_ecs.types.string_map


class DockerVolumeConfiguration(TypedDict, closed=True):
    scope: NotRequired["capo_ecs.types.scope.Scope"]
    """<p>The scope for the Docker volume that determines its lifecycle. Docker volumes that are scoped to a <code>task</code> are automatically provisioned when the task starts and destroyed when the task stops. Docker volumes that are scoped as <code>shared</code> persist after the task stops.</p>"""
    autoprovision: NotRequired["capo_ecs.types.boxed_boolean.BoxedBoolean"]
    """<p>If this value is <code>true</code>, the Docker volume is created if it doesn't already exist.</p> <note> <p>This field is only used if the <code>scope</code> is <code>shared</code>.</p> </note>"""
    driver: NotRequired["capo_ecs.types.string.String"]
    """<p>The Docker volume driver to use. The driver value must match the driver name provided by Docker because it is used for task placement. If the driver was installed using the Docker plugin CLI, use <code>docker plugin ls</code> to retrieve the driver name from your container instance. If the driver was installed using another method, use Docker plugin discovery to retrieve the driver name. This parameter maps to <code>Driver</code> in the docker container create command and the <code>xxdriver</code> option to docker volume create.</p>"""
    driver_opts: NotRequired["capo_ecs.types.string_map.StringMap"]
    """<p>A map of Docker driver-specific options passed through. This parameter maps to <code>DriverOpts</code> in the docker create-volume command and the <code>xxopt</code> option to docker volume create.</p>"""
    labels: NotRequired["capo_ecs.types.string_map.StringMap"]
    """<p>Custom metadata to add to your Docker volume. This parameter maps to <code>Labels</code> in the docker container create command and the <code>xxlabel</code> option to docker volume create.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DockerVolumeConfiguration) -> dict:
    out: dict = {}
    if "scope" in value:
        import capo_ecs.types.scope

        out["scope"] = capo_ecs.types.scope._serialize_aws_json_1_1(value["scope"])
    if "autoprovision" in value:
        out["autoprovision"] = value["autoprovision"]
    if "driver" in value:
        out["driver"] = value["driver"]
    if "driver_opts" in value:
        import capo_ecs.types.string_map

        out["driverOpts"] = capo_ecs.types.string_map._serialize_aws_json_1_1(
            value["driver_opts"]
        )
    if "labels" in value:
        import capo_ecs.types.string_map

        out["labels"] = capo_ecs.types.string_map._serialize_aws_json_1_1(
            value["labels"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DockerVolumeConfiguration:
    out: DockerVolumeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("scope") is not None:
        import capo_ecs.types.scope

        out["scope"] = capo_ecs.types.scope._deserialize_aws_json_1_1(data["scope"])
    if data.get("autoprovision") is not None:
        out["autoprovision"] = data["autoprovision"]
    if data.get("driver") is not None:
        out["driver"] = data["driver"]
    if data.get("driverOpts") is not None:
        import capo_ecs.types.string_map

        out["driver_opts"] = capo_ecs.types.string_map._deserialize_aws_json_1_1(
            data["driverOpts"]
        )
    if data.get("labels") is not None:
        import capo_ecs.types.string_map

        out["labels"] = capo_ecs.types.string_map._deserialize_aws_json_1_1(
            data["labels"]
        )
    return out
