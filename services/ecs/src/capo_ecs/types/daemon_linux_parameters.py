"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonLinuxParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_boolean
    import capo_ecs.types.devices_list
    import capo_ecs.types.kernel_capabilities
    import capo_ecs.types.tmpfs_list


class DaemonLinuxParameters(TypedDict, closed=True):
    capabilities: NotRequired["capo_ecs.types.kernel_capabilities.KernelCapabilities"]
    """<p>The Linux capabilities for the container that are added to or dropped from the default configuration provided by Docker.</p>"""
    devices: NotRequired["capo_ecs.types.devices_list.DevicesList"]
    """<p>Any host devices to expose to the container.</p>"""
    init_process_enabled: NotRequired["capo_ecs.types.boxed_boolean.BoxedBoolean"]
    """<p>Run an <code>init</code> process inside the container that forwards signals and reaps processes.</p>"""
    tmpfs: NotRequired["capo_ecs.types.tmpfs_list.TmpfsList"]
    """<p>The container path, mount options, and size (in MiB) of the tmpfs mount.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DaemonLinuxParameters) -> dict:
    out: dict = {}
    if "capabilities" in value:
        import capo_ecs.types.kernel_capabilities

        out["capabilities"] = (
            capo_ecs.types.kernel_capabilities._serialize_aws_json_1_1(
                value["capabilities"]
            )
        )
    if "devices" in value:
        import capo_ecs.types.devices_list

        out["devices"] = capo_ecs.types.devices_list._serialize_aws_json_1_1(
            value["devices"]
        )
    if "init_process_enabled" in value:
        out["initProcessEnabled"] = value["init_process_enabled"]
    if "tmpfs" in value:
        import capo_ecs.types.tmpfs_list

        out["tmpfs"] = capo_ecs.types.tmpfs_list._serialize_aws_json_1_1(value["tmpfs"])
    return out


def _deserialize_aws_json_1_1(data: dict) -> DaemonLinuxParameters:
    out: DaemonLinuxParameters = {}  # type: ignore[typeddict-item]
    if data.get("capabilities") is not None:
        import capo_ecs.types.kernel_capabilities

        out["capabilities"] = (
            capo_ecs.types.kernel_capabilities._deserialize_aws_json_1_1(
                data["capabilities"]
            )
        )
    if data.get("devices") is not None:
        import capo_ecs.types.devices_list

        out["devices"] = capo_ecs.types.devices_list._deserialize_aws_json_1_1(
            data["devices"]
        )
    if data.get("initProcessEnabled") is not None:
        out["init_process_enabled"] = data["initProcessEnabled"]
    if data.get("tmpfs") is not None:
        import capo_ecs.types.tmpfs_list

        out["tmpfs"] = capo_ecs.types.tmpfs_list._deserialize_aws_json_1_1(
            data["tmpfs"]
        )
    return out
