"""Generated from Smithy shape ``com.amazonaws.omics#InlineSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.inline_setting

InlineSettings: TypeAlias = list["capo_omics.types.inline_setting.InlineSetting"]


# --- restJson1 ser/de ---
def _serialize_json(value: InlineSettings) -> list:
    import capo_omics.types.inline_setting

    out: list = []
    for item in value:
        out.append(capo_omics.types.inline_setting._serialize_json(item))
    return out
