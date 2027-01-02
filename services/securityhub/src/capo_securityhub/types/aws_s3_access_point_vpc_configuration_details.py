"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3AccessPointVpcConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsS3AccessPointVpcConfigurationDetails(TypedDict, closed=True):
    vpc_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> If this field is specified, this access point will only allow connections from the specified VPC ID. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3AccessPointVpcConfigurationDetails) -> dict:
    out: dict = {}
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    return out


def _deserialize_json(data: dict) -> AwsS3AccessPointVpcConfigurationDetails:
    out: AwsS3AccessPointVpcConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    return out
