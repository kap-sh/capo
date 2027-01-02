"""Generated from Smithy shape ``com.amazonaws.omics#StatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.share_status

StatusList: TypeAlias = list["capo_omics.types.share_status.ShareStatus"]


# --- restJson1 ser/de ---
def _serialize_json(value: StatusList) -> list:
    return list(value)
