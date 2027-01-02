"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.quote_specification

QuoteSpecificationList: TypeAlias = list[
    "capo_outposts.types.quote_specification.QuoteSpecification"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuoteSpecificationList:
    import capo_outposts.types.quote_specification

    out: QuoteSpecificationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.quote_specification._deserialize_json(item))
    return out
