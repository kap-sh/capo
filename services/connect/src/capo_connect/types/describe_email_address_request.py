"""Generated from Smithy shape ``com.amazonaws.connect#DescribeEmailAddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.email_address_id
    import capo_connect.types.instance_id


class DescribeEmailAddressRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    email_address_id: "capo_connect.types.email_address_id.EmailAddressId"
    """<p>The identifier of the email address.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeEmailAddressRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeEmailAddressRequest:
    out: DescribeEmailAddressRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("EmailAddressId") is not None:
        out["email_address_id"] = data["EmailAddressId"]
    else:
        out["email_address_id"] = ""
    return out
