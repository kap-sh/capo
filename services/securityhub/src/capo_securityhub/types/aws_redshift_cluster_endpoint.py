"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRedshiftClusterEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsRedshiftClusterEndpoint(TypedDict, closed=True):
    address: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The DNS address of the cluster.</p>"""
    port: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The port that the database engine listens on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRedshiftClusterEndpoint) -> dict:
    out: dict = {}
    if "address" in value:
        out["Address"] = value["address"]
    if "port" in value:
        out["Port"] = value["port"]
    return out


def _deserialize_json(data: dict) -> AwsRedshiftClusterEndpoint:
    out: AwsRedshiftClusterEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    return out
