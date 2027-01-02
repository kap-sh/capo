"""Generated from Smithy shape ``com.amazonaws.macie2#Pages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.page

Pages: TypeAlias = list["capo_macie2.types.page.Page"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Pages:
    import capo_macie2.types.page

    out: Pages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.page._deserialize_json(item))
    return out
