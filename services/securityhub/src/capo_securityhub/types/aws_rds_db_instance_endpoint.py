"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbInstanceEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsRdsDbInstanceEndpoint(TypedDict, closed=True):
    address: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Specifies the DNS address of the DB instance.</p>"""
    port: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>Specifies the port that the database engine is listening on.</p>"""
    hosted_zone_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Specifies the ID that Amazon Route 53 assigns when you create a hosted zone.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbInstanceEndpoint) -> dict:
    out: dict = {}
    if "address" in value:
        out["Address"] = value["address"]
    if "port" in value:
        out["Port"] = value["port"]
    if "hosted_zone_id" in value:
        out["HostedZoneId"] = value["hosted_zone_id"]
    return out


def _deserialize_json(data: dict) -> AwsRdsDbInstanceEndpoint:
    out: AwsRdsDbInstanceEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    if data.get("HostedZoneId") is not None:
        out["hosted_zone_id"] = data["HostedZoneId"]
    return out
