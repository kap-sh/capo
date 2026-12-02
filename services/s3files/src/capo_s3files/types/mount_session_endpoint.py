"""Generated from Smithy shape ``com.amazonaws.s3files#MountSessionEndpoint``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_s3files.types.availability_zone_id
    import capo_s3files.types.ipv4_address
    import capo_s3files.types.ipv6_address
    import capo_s3files.types.mount_token


class MountSessionEndpoint(TypedDict, closed=True):
    availability_zone_id: NotRequired[
        "capo_s3files.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone in which the endpoint is located.</p>"""
    ipv4_address: NotRequired["capo_s3files.types.ipv4_address.Ipv4Address"]
    """<p>The IPv4 address to connect to for this endpoint.</p>"""
    ipv6_address: NotRequired["capo_s3files.types.ipv6_address.Ipv6Address"]
    """<p>The IPv6 address to connect to for this endpoint.</p>"""
    port: NotRequired["int"]
    """<p>The port to connect to for this endpoint.</p>"""
    mount_token: NotRequired["capo_s3files.types.mount_token.MountToken"]
    """<p>An opaque token that the client presents when it connects to this endpoint to mount the file system. Treat the mount token as a credential and keep it secret.</p>"""
    issued_at: NotRequired["datetime.datetime"]
    """<p>The time at which this endpoint was issued.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: MountSessionEndpoint) -> dict:
    out: dict = {}
    if "availability_zone_id" in value:
        out["availabilityZoneId"] = value["availability_zone_id"]
    if "ipv4_address" in value:
        out["ipv4Address"] = value["ipv4_address"]
    if "ipv6_address" in value:
        out["ipv6Address"] = value["ipv6_address"]
    if "port" in value:
        out["port"] = value["port"]
    if "mount_token" in value:
        out["mountToken"] = value["mount_token"]
    if "issued_at" in value:
        import capo_s3files.types._prelude.timestamp

        out["issuedAt"] = capo_s3files.types._prelude.timestamp.serialize_json(
            value["issued_at"]
        )
    return out


def deserialize_json(data: dict) -> MountSessionEndpoint:
    out: MountSessionEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZoneId") is not None:
        out["availability_zone_id"] = data["availabilityZoneId"]
    if data.get("ipv4Address") is not None:
        out["ipv4_address"] = data["ipv4Address"]
    if data.get("ipv6Address") is not None:
        out["ipv6_address"] = data["ipv6Address"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("mountToken") is not None:
        out["mount_token"] = data["mountToken"]
    if data.get("issuedAt") is not None:
        import capo_s3files.types._prelude.timestamp

        out["issued_at"] = capo_s3files.types._prelude.timestamp.deserialize_json(
            data["issuedAt"]
        )
    return out


def redact_sensitive(value: MountSessionEndpoint) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "mount_token" in value:
        out["mount_token"] = "*** Sensitive Data Redacted ***"
    return out
