"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#UpdateAcceleratorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.generic_boolean
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.ip_address_type
    import capo_global_accelerator.types.ip_addresses


class UpdateAcceleratorRequest(TypedDict, closed=True):
    accelerator_arn: "capo_global_accelerator.types.generic_string.GenericString"
    """<p>The Amazon Resource Name (ARN) of the accelerator to update.</p>"""
    name: NotRequired["capo_global_accelerator.types.generic_string.GenericString"]
    """<p>The name of the accelerator. The name can have a maximum of 64 characters, must contain only alphanumeric characters, periods (.), or hyphens (-), and must not begin or end with a hyphen or period.</p>"""
    ip_address_type: NotRequired[
        "capo_global_accelerator.types.ip_address_type.IpAddressType"
    ]
    """<p>The IP address type that an accelerator supports. For a standard accelerator, the value can be IPV4 or DUAL_STACK.</p>"""
    ip_addresses: NotRequired["capo_global_accelerator.types.ip_addresses.IpAddresses"]
    """<p>The IP addresses for an accelerator. Specify one or two IPv4 addresses. Do not include the /32 suffix.</p> <p>You can update IP addresses only for an accelerator that you created with at least one BYOIP address. You can't update an accelerator that has only IP addresses provided by Global Accelerator to use BYOIP addresses. Instead, create a new accelerator with your BYOIP addresses.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.update-accelerator.html">Update an accelerator to change your IP addresses</a> in the <i>Global Accelerator Developer Guide</i>.</p>"""
    enabled: NotRequired["capo_global_accelerator.types.generic_boolean.GenericBoolean"]
    """<p>Indicates whether an accelerator is enabled. The value is true or false. The default value is true. </p> <p>If the value is set to true, the accelerator cannot be deleted. If set to false, the accelerator can be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateAcceleratorRequest) -> dict:
    out: dict = {}
    out["AcceleratorArn"] = value["accelerator_arn"]
    if "name" in value:
        out["Name"] = value["name"]
    if "ip_address_type" in value:
        import capo_global_accelerator.types.ip_address_type

        out["IpAddressType"] = (
            capo_global_accelerator.types.ip_address_type._serialize_aws_json_1_1(
                value["ip_address_type"]
            )
        )
    if "ip_addresses" in value:
        import capo_global_accelerator.types.ip_addresses

        out["IpAddresses"] = (
            capo_global_accelerator.types.ip_addresses._serialize_aws_json_1_1(
                value["ip_addresses"]
            )
        )
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out
