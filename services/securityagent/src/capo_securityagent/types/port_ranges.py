"""Generated from Smithy shape ``com.amazonaws.securityagent#PortRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.port_range

PortRanges: TypeAlias = list["capo_securityagent.types.port_range.PortRange"]


# --- restJson1 ser/de ---
def _serialize_json(value: PortRanges) -> list:
    return list(value)
