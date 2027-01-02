"""Generated from Smithy shape ``com.amazonaws.guardduty#PortProbeDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.local_ip_details
    import capo_guardduty.types.local_port_details
    import capo_guardduty.types.remote_ip_details


class PortProbeDetail(TypedDict, closed=True):
    local_port_details: NotRequired[
        "capo_guardduty.types.local_port_details.LocalPortDetails"
    ]
    """<p>The local port information of the connection.</p>"""
    local_ip_details: NotRequired[
        "capo_guardduty.types.local_ip_details.LocalIpDetails"
    ]
    """<p>The local IP information of the connection.</p>"""
    remote_ip_details: NotRequired[
        "capo_guardduty.types.remote_ip_details.RemoteIpDetails"
    ]
    """<p>The remote IP information of the connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PortProbeDetail:
    out: PortProbeDetail = {}  # type: ignore[typeddict-item]
    if data.get("localPortDetails") is not None:
        import capo_guardduty.types.local_port_details

        out["local_port_details"] = (
            capo_guardduty.types.local_port_details._deserialize_json(
                data["localPortDetails"]
            )
        )
    if data.get("localIpDetails") is not None:
        import capo_guardduty.types.local_ip_details

        out["local_ip_details"] = (
            capo_guardduty.types.local_ip_details._deserialize_json(
                data["localIpDetails"]
            )
        )
    if data.get("remoteIpDetails") is not None:
        import capo_guardduty.types.remote_ip_details

        out["remote_ip_details"] = (
            capo_guardduty.types.remote_ip_details._deserialize_json(
                data["remoteIpDetails"]
            )
        )
    return out


def _redact_sensitive(value: PortProbeDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "local_ip_details" in value:
        import capo_guardduty.types.local_ip_details

        out["local_ip_details"] = (
            capo_guardduty.types.local_ip_details._redact_sensitive(
                value["local_ip_details"]
            )
        )
    if "remote_ip_details" in value:
        import capo_guardduty.types.remote_ip_details

        out["remote_ip_details"] = (
            capo_guardduty.types.remote_ip_details._redact_sensitive(
                value["remote_ip_details"]
            )
        )
    return out
