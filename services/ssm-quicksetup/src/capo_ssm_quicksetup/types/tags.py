"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.tag_entry

Tags: TypeAlias = list["capo_ssm_quicksetup.types.tag_entry.TagEntry"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Tags:
    import capo_ssm_quicksetup.types.tag_entry

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_quicksetup.types.tag_entry._deserialize_json(item))
    return out
