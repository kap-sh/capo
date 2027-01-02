"""Generated from Smithy shape ``com.amazonaws.ssmsap#HostList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.host

HostList: TypeAlias = list["capo_ssm_sap.types.host.Host"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HostList:
    import capo_ssm_sap.types.host

    out: HostList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.host._deserialize_json(item))
    return out
