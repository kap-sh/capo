"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.integer
    import capo_lightsail.types.non_empty_string


class RelationalDatabaseEndpoint(TypedDict, closed=True):
    port: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>Specifies the port that the database is listening on.</p>"""
    address: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>Specifies the DNS address of the database.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RelationalDatabaseEndpoint:
    out: RelationalDatabaseEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("address") is not None:
        out["address"] = data["address"]
    return out
