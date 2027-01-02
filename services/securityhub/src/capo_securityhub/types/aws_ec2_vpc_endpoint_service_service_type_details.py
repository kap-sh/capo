"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2VpcEndpointServiceServiceTypeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEc2VpcEndpointServiceServiceTypeDetails(TypedDict, closed=True):
    service_type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of service.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2VpcEndpointServiceServiceTypeDetails) -> dict:
    out: dict = {}
    if "service_type" in value:
        out["ServiceType"] = value["service_type"]
    return out


def _deserialize_json(data: dict) -> AwsEc2VpcEndpointServiceServiceTypeDetails:
    out: AwsEc2VpcEndpointServiceServiceTypeDetails = {}  # type: ignore[typeddict-item]
    if data.get("ServiceType") is not None:
        out["service_type"] = data["ServiceType"]
    return out
