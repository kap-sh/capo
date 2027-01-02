"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRoute53HostedZoneVpcDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsRoute53HostedZoneVpcDetails(TypedDict, closed=True):
    id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The identifier of an Amazon VPC. </p>"""
    region: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Web Services Region that an Amazon VPC was created in.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRoute53HostedZoneVpcDetails) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "region" in value:
        out["Region"] = value["region"]
    return out


def _deserialize_json(data: dict) -> AwsRoute53HostedZoneVpcDetails:
    out: AwsRoute53HostedZoneVpcDetails = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    return out
