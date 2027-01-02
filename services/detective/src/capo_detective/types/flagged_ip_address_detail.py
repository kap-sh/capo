"""Generated from Smithy shape ``com.amazonaws.detective#FlaggedIpAddressDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.ip_address
    import capo_detective.types.reason


class FlaggedIpAddressDetail(TypedDict, closed=True):
    ip_address: NotRequired["capo_detective.types.ip_address.IpAddress"]
    """<p>IP address of the suspicious entity.</p>"""
    reason: NotRequired["capo_detective.types.reason.Reason"]
    """<p>Details the reason the IP address was flagged as suspicious.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlaggedIpAddressDetail:
    out: FlaggedIpAddressDetail = {}  # type: ignore[typeddict-item]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("Reason") is not None:
        import capo_detective.types.reason

        out["reason"] = capo_detective.types.reason._deserialize_json(data["Reason"])
    return out
