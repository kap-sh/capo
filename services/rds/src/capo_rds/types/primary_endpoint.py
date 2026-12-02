"""Generated from Smithy shape ``com.amazonaws.rds#PrimaryEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class PrimaryEndpoint(TypedDict, closed=True):
    address: NotRequired["capo_rds.types.string.String"]
    """<p>Specifies the DNS address of the DB instance that currently has the primary role. This address doesn't change when the DB instance is renamed.</p>"""
    hosted_zone_id: NotRequired["capo_rds.types.string.String"]
    """<p>Specifies the ID that Amazon Route 53 assigns when you create a hosted zone.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: PrimaryEndpoint, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "address" in value:
        pairs.append((f"{key_prefix}Address", str(value["address"])))
    if "hosted_zone_id" in value:
        pairs.append((f"{key_prefix}HostedZoneId", str(value["hosted_zone_id"])))


def deserialize_query(el: Element) -> PrimaryEndpoint:
    out: PrimaryEndpoint = {}  # type: ignore[typeddict-item]
    child_address = el.find("Address")
    if child_address is not None:
        out["address"] = str(child_address.text or "")
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    return out
