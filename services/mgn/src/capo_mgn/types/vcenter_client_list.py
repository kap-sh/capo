"""Generated from Smithy shape ``com.amazonaws.mgn#VcenterClientList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.vcenter_client

VcenterClientList: TypeAlias = list["capo_mgn.types.vcenter_client.VcenterClient"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VcenterClientList:
    import capo_mgn.types.vcenter_client

    out: VcenterClientList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.vcenter_client._deserialize_json(item))
    return out


def _redact_sensitive(value: VcenterClientList) -> list[Any]:
    import capo_mgn.types.vcenter_client

    return [capo_mgn.types.vcenter_client._redact_sensitive(item) for item in value]
