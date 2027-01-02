"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails(TypedDict, closed=True):
    code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The status code. </p>"""
    message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The status message. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails,
) -> dict:
    out: dict = {}
    if "code" in value:
        out["Code"] = value["code"]
    if "message" in value:
        out["Message"] = value["message"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails:
    out: AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
