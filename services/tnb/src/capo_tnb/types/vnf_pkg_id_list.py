"""Generated from Smithy shape ``com.amazonaws.tnb#VnfPkgIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_tnb.types.vnf_pkg_id

VnfPkgIdList: TypeAlias = list["capo_tnb.types.vnf_pkg_id.VnfPkgId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VnfPkgIdList:
    return [item for item in data if item is not None]
