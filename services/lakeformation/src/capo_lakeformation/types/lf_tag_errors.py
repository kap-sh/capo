"""Generated from Smithy shape ``com.amazonaws.lakeformation#LFTagErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.lf_tag_error

LFTagErrors: TypeAlias = list["capo_lakeformation.types.lf_tag_error.LFTagError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LFTagErrors:
    import capo_lakeformation.types.lf_tag_error

    out: LFTagErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.lf_tag_error._deserialize_json(item))
    return out
