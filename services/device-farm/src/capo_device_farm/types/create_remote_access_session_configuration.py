"""Generated from Smithy shape ``com.amazonaws.devicefarm#CreateRemoteAccessSessionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_names
    import capo_device_farm.types.auxiliary_app_arn_list
    import capo_device_farm.types.billing_method
    import capo_device_farm.types.device_proxy
    import capo_device_farm.types.remote_access_parameters


class CreateRemoteAccessSessionConfiguration(TypedDict, closed=True):
    auxiliary_apps: NotRequired[
        "capo_device_farm.types.auxiliary_app_arn_list.AuxiliaryAppArnList"
    ]
    """<p>A list of upload ARNs for app packages to be installed onto your device. (Maximum 3)</p>"""
    billing_method: NotRequired["capo_device_farm.types.billing_method.BillingMethod"]
    """<p>The billing method for the remote access session.</p>"""
    vpce_configuration_arns: NotRequired[
        "capo_device_farm.types.amazon_resource_names.AmazonResourceNames"
    ]
    """<p>An array of ARNs included in the VPC endpoint configuration.</p>"""
    device_proxy: NotRequired["capo_device_farm.types.device_proxy.DeviceProxy"]
    """<p>The device proxy to be configured on the device for the remote access session.</p>"""
    parameters: NotRequired[
        "capo_device_farm.types.remote_access_parameters.RemoteAccessParameters"
    ]
    """<p>The name-value string pairs that specify additional settings for the remote access session.</p> <ul> <li> <p> <code>appium:version</code>: The major version of the Appium server to use for the session (for example, 2 or 3). The service might reject the selected version if it is not available for the selected device.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateRemoteAccessSessionConfiguration) -> dict:
    out: dict = {}
    if "auxiliary_apps" in value:
        import capo_device_farm.types.auxiliary_app_arn_list

        out["auxiliaryApps"] = (
            capo_device_farm.types.auxiliary_app_arn_list._serialize_aws_json_1_1(
                value["auxiliary_apps"]
            )
        )
    if "billing_method" in value:
        import capo_device_farm.types.billing_method

        out["billingMethod"] = (
            capo_device_farm.types.billing_method._serialize_aws_json_1_1(
                value["billing_method"]
            )
        )
    if "vpce_configuration_arns" in value:
        import capo_device_farm.types.amazon_resource_names

        out["vpceConfigurationArns"] = (
            capo_device_farm.types.amazon_resource_names._serialize_aws_json_1_1(
                value["vpce_configuration_arns"]
            )
        )
    if "device_proxy" in value:
        import capo_device_farm.types.device_proxy

        out["deviceProxy"] = (
            capo_device_farm.types.device_proxy._serialize_aws_json_1_1(
                value["device_proxy"]
            )
        )
    if "parameters" in value:
        import capo_device_farm.types.remote_access_parameters

        out["parameters"] = (
            capo_device_farm.types.remote_access_parameters._serialize_aws_json_1_1(
                value["parameters"]
            )
        )
    return out
