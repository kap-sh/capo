"""Generated from Smithy shape ``com.amazonaws.devicefarm#InstanceProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name
    import capo_device_farm.types.boolean
    import capo_device_farm.types.message
    import capo_device_farm.types.name
    import capo_device_farm.types.package_ids


class InstanceProfile(TypedDict, closed=True):
    arn: NotRequired["capo_device_farm.types.amazon_resource_name.AmazonResourceName"]
    """<p>The Amazon Resource Name (ARN) of the instance profile.</p>"""
    package_cleanup: NotRequired["capo_device_farm.types.boolean.Boolean"]
    """<p>When set to <code>true</code>, Device Farm removes app packages after a test run. The default value is <code>false</code> for private devices.</p>"""
    exclude_app_packages_from_cleanup: NotRequired[
        "capo_device_farm.types.package_ids.PackageIds"
    ]
    """<p>An array of strings containing the list of app packages that should not be cleaned up from the device after a test run completes.</p> <p>The list of packages is considered only if you set <code>packageCleanup</code> to <code>true</code>.</p>"""
    reboot_after_use: NotRequired["capo_device_farm.types.boolean.Boolean"]
    """<p>When set to <code>true</code>, Device Farm reboots the instance after a test run. The default value is <code>true</code>.</p>"""
    name: NotRequired["capo_device_farm.types.name.Name"]
    """<p>The name of the instance profile.</p>"""
    description: NotRequired["capo_device_farm.types.message.Message"]
    """<p>The description of the instance profile.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceProfile:
    out: InstanceProfile = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("packageCleanup") is not None:
        out["package_cleanup"] = data["packageCleanup"]
    if data.get("excludeAppPackagesFromCleanup") is not None:
        import capo_device_farm.types.package_ids

        out["exclude_app_packages_from_cleanup"] = (
            capo_device_farm.types.package_ids._deserialize_aws_json_1_1(
                data["excludeAppPackagesFromCleanup"]
            )
        )
    if data.get("rebootAfterUse") is not None:
        out["reboot_after_use"] = data["rebootAfterUse"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
