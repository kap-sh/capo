"""Generated from Smithy shape ``com.amazonaws.ebs#ChangedBlocks``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ebs.types.changed_block

ChangedBlocks: TypeAlias = list["capo_ebs.types.changed_block.ChangedBlock"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangedBlocks:
    import capo_ebs.types.changed_block

    out: ChangedBlocks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ebs.types.changed_block._deserialize_json(item))
    return out


def _redact_sensitive(value: ChangedBlocks) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
