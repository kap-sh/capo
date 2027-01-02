"""Generated from Smithy shape ``com.amazonaws.ssmsap#IpAddressMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.allocation_type


class IpAddressMember(TypedDict, closed=True):
    ip_address: NotRequired["str"]
    """<p>The IP address.</p>"""
    primary: NotRequired["bool"]
    """<p>The primary IP address.</p>"""
    allocation_type: NotRequired["capo_ssm_sap.types.allocation_type.AllocationType"]
    """<p>The type of allocation for the IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IpAddressMember:
    out: IpAddressMember = {}  # type: ignore[typeddict-item]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("Primary") is not None:
        out["primary"] = data["Primary"]
    if data.get("AllocationType") is not None:
        import capo_ssm_sap.types.allocation_type

        out["allocation_type"] = capo_ssm_sap.types.allocation_type._deserialize_json(
            data["AllocationType"]
        )
    return out
