"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.quote_option

QuoteOptionList: TypeAlias = list["capo_outposts.types.quote_option.QuoteOption"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuoteOptionList:
    import capo_outposts.types.quote_option

    out: QuoteOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.quote_option._deserialize_json(item))
    return out
