"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRedshiftClusterElasticIpStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsRedshiftClusterElasticIpStatus(TypedDict, closed=True):
    elastic_ip: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The elastic IP address for the cluster.</p>"""
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The status of the elastic IP address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRedshiftClusterElasticIpStatus) -> dict:
    out: dict = {}
    if "elastic_ip" in value:
        out["ElasticIp"] = value["elastic_ip"]
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> AwsRedshiftClusterElasticIpStatus:
    out: AwsRedshiftClusterElasticIpStatus = {}  # type: ignore[typeddict-item]
    if data.get("ElasticIp") is not None:
        out["elastic_ip"] = data["ElasticIp"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
