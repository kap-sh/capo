"""Generated from Smithy shape ``com.amazonaws.networkmonitor#ProbeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmonitor.types.probe

ProbeList: TypeAlias = list["capo_networkmonitor.types.probe.Probe"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProbeList:
    import capo_networkmonitor.types.probe

    out: ProbeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmonitor.types.probe._deserialize_json(item))
    return out
