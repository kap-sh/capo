"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRoute53HostedZoneObjectDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_route53_hosted_zone_config_details
    import capo_securityhub.types.non_empty_string


class AwsRoute53HostedZoneObjectDetails(TypedDict, closed=True):
    id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The ID that Route 53 assigns to the hosted zone when you create it. </p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the domain. For public hosted zones, this is the name that you have registered with your DNS registrar.</p>"""
    config: NotRequired[
        "capo_securityhub.types.aws_route53_hosted_zone_config_details.AwsRoute53HostedZoneConfigDetails"
    ]
    """<p> An object that includes the <code>Comment</code> element.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRoute53HostedZoneObjectDetails) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "config" in value:
        import capo_securityhub.types.aws_route53_hosted_zone_config_details

        out["Config"] = (
            capo_securityhub.types.aws_route53_hosted_zone_config_details._serialize_json(
                value["config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsRoute53HostedZoneObjectDetails:
    out: AwsRoute53HostedZoneObjectDetails = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Config") is not None:
        import capo_securityhub.types.aws_route53_hosted_zone_config_details

        out["config"] = (
            capo_securityhub.types.aws_route53_hosted_zone_config_details._deserialize_json(
                data["Config"]
            )
        )
    return out
