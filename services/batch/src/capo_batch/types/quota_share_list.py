"""Generated from Smithy shape ``com.amazonaws.batch#QuotaShareList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.quota_share_detail

QuotaShareList: TypeAlias = list["capo_batch.types.quota_share_detail.QuotaShareDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuotaShareList:
    import capo_batch.types.quota_share_detail

    out: QuotaShareList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.quota_share_detail._deserialize_json(item))
    return out
