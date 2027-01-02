"""Generated from Smithy shape ``com.amazonaws.batch#TmpfsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.tmpfs

TmpfsList: TypeAlias = list["capo_batch.types.tmpfs.Tmpfs"]


# --- restJson1 ser/de ---
def _serialize_json(value: TmpfsList) -> list:
    import capo_batch.types.tmpfs

    out: list = []
    for item in value:
        out.append(capo_batch.types.tmpfs._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TmpfsList:
    import capo_batch.types.tmpfs

    out: TmpfsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.tmpfs._deserialize_json(item))
    return out
