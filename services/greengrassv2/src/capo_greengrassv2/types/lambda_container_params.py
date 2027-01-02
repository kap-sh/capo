"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaContainerParams``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.lambda_device_list
    import capo_greengrassv2.types.lambda_volume_list
    import capo_greengrassv2.types.optional_boolean
    import capo_greengrassv2.types.optional_integer


class LambdaContainerParams(TypedDict, closed=True):
    memory_size_in_kb: NotRequired[
        "capo_greengrassv2.types.optional_integer.OptionalInteger"
    ]
    """<p>The memory size of the container, expressed in kilobytes.</p> <p>Default: <code>16384</code> (16 MB)</p>"""
    mount_ro_sysfs: NotRequired[
        "capo_greengrassv2.types.optional_boolean.OptionalBoolean"
    ]
    """<p>Whether or not the container can read information from the device's <code>/sys</code> folder.</p> <p>Default: <code>false</code> </p>"""
    volumes: NotRequired["capo_greengrassv2.types.lambda_volume_list.LambdaVolumeList"]
    """<p>The list of volumes that the container can access.</p>"""
    devices: NotRequired["capo_greengrassv2.types.lambda_device_list.LambdaDeviceList"]
    """<p>The list of system devices that the container can access.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaContainerParams) -> dict:
    out: dict = {}
    if "memory_size_in_kb" in value:
        out["memorySizeInKB"] = value["memory_size_in_kb"]
    if "mount_ro_sysfs" in value:
        out["mountROSysfs"] = value["mount_ro_sysfs"]
    if "volumes" in value:
        import capo_greengrassv2.types.lambda_volume_list

        out["volumes"] = capo_greengrassv2.types.lambda_volume_list._serialize_json(
            value["volumes"]
        )
    if "devices" in value:
        import capo_greengrassv2.types.lambda_device_list

        out["devices"] = capo_greengrassv2.types.lambda_device_list._serialize_json(
            value["devices"]
        )
    return out
