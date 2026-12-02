"""Generated from Smithy shape ``com.amazonaws.efs#MountSessionEndpoint``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.availability_zone_id
    import capo_efs.types.ip_address
    import capo_efs.types.ipv6_address
    import capo_efs.types.mount_session_port
    import capo_efs.types.mount_token
    import capo_efs.types.timestamp


class MountSessionEndpoint(TypedDict, closed=True):
    availability_zone_id: NotRequired[
        "capo_efs.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone in which the endpoint is located.</p>"""
    ipv4_address: NotRequired["capo_efs.types.ip_address.IpAddress"]
    """<p>The IPv4 address to connect to for this endpoint.</p>"""
    ipv6_address: NotRequired["capo_efs.types.ipv6_address.Ipv6Address"]
    """<p>The IPv6 address to connect to for this endpoint.</p>"""
    port: "capo_efs.types.mount_session_port.MountSessionPort"
    """<p>The port to connect to for this endpoint.</p>"""
    mount_token: NotRequired["capo_efs.types.mount_token.MountToken"]
    """<p>An opaque token that the client presents when it connects to this endpoint to mount the file system. Treat the mount token as a credential and keep it secret.</p>"""
    issued_at: NotRequired["capo_efs.types.timestamp.Timestamp"]
    """<p>The time at which this endpoint was issued.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: MountSessionEndpoint) -> dict:
    out: dict = {}
    if "availability_zone_id" in value:
        out["AvailabilityZoneId"] = value["availability_zone_id"]
    if "ipv4_address" in value:
        out["Ipv4Address"] = value["ipv4_address"]
    if "ipv6_address" in value:
        out["Ipv6Address"] = value["ipv6_address"]
    out["Port"] = value.get("port", 0)
    if "mount_token" in value:
        out["MountToken"] = value["mount_token"]
    if "issued_at" in value:
        import capo_efs.types.timestamp

        out["IssuedAt"] = capo_efs.types.timestamp.serialize_json(value["issued_at"])
    return out


def deserialize_json(data: dict) -> MountSessionEndpoint:
    out: MountSessionEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("Ipv4Address") is not None:
        out["ipv4_address"] = data["Ipv4Address"]
    if data.get("Ipv6Address") is not None:
        out["ipv6_address"] = data["Ipv6Address"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    else:
        out["port"] = 0
    if data.get("MountToken") is not None:
        out["mount_token"] = data["MountToken"]
    if data.get("IssuedAt") is not None:
        import capo_efs.types.timestamp

        out["issued_at"] = capo_efs.types.timestamp.deserialize_json(data["IssuedAt"])
    return out


def redact_sensitive(value: MountSessionEndpoint) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "mount_token" in value:
        out["mount_token"] = "*** Sensitive Data Redacted ***"
    return out
