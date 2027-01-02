"""Generated from Smithy shape ``com.amazonaws.inspector2#AwsEc2InstanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.ip_v4_address_list
    import capo_inspector2.types.ip_v6_address_list
    import capo_inspector2.types.non_empty_string
    import capo_inspector2.types.platform


class AwsEc2InstanceDetails(TypedDict, closed=True):
    type: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The type of the Amazon EC2 instance.</p>"""
    image_id: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The image ID of the Amazon EC2 instance.</p>"""
    ip_v4_addresses: NotRequired[
        "capo_inspector2.types.ip_v4_address_list.IpV4AddressList"
    ]
    """<p>The IPv4 addresses of the Amazon EC2 instance.</p>"""
    ip_v6_addresses: NotRequired[
        "capo_inspector2.types.ip_v6_address_list.IpV6AddressList"
    ]
    """<p>The IPv6 addresses of the Amazon EC2 instance.</p>"""
    key_name: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The name of the key pair used to launch the Amazon EC2 instance.</p>"""
    iam_instance_profile_arn: NotRequired[
        "capo_inspector2.types.non_empty_string.NonEmptyString"
    ]
    """<p>The IAM instance profile ARN of the Amazon EC2 instance.</p>"""
    vpc_id: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The VPC ID of the Amazon EC2 instance.</p>"""
    subnet_id: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The subnet ID of the Amazon EC2 instance.</p>"""
    launched_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The date and time the Amazon EC2 instance was launched at.</p>"""
    platform: NotRequired["capo_inspector2.types.platform.Platform"]
    """<p>The platform of the Amazon EC2 instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AwsEc2InstanceDetails:
    out: AwsEc2InstanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("imageId") is not None:
        out["image_id"] = data["imageId"]
    if data.get("ipV4Addresses") is not None:
        import capo_inspector2.types.ip_v4_address_list

        out["ip_v4_addresses"] = (
            capo_inspector2.types.ip_v4_address_list._deserialize_json(
                data["ipV4Addresses"]
            )
        )
    if data.get("ipV6Addresses") is not None:
        import capo_inspector2.types.ip_v6_address_list

        out["ip_v6_addresses"] = (
            capo_inspector2.types.ip_v6_address_list._deserialize_json(
                data["ipV6Addresses"]
            )
        )
    if data.get("keyName") is not None:
        out["key_name"] = data["keyName"]
    if data.get("iamInstanceProfileArn") is not None:
        out["iam_instance_profile_arn"] = data["iamInstanceProfileArn"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("subnetId") is not None:
        out["subnet_id"] = data["subnetId"]
    if data.get("launchedAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["launched_at"] = (
            capo_inspector2.types.date_time_timestamp._deserialize_json(
                data["launchedAt"]
            )
        )
    if data.get("platform") is not None:
        out["platform"] = data["platform"]
    return out
