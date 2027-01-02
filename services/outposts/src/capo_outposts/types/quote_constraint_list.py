"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteConstraintList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.quote_constraint

QuoteConstraintList: TypeAlias = list[
    "capo_outposts.types.quote_constraint.QuoteConstraint"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuoteConstraintList) -> list:
    import capo_outposts.types.quote_constraint

    out: list = []
    for item in value:
        out.append(capo_outposts.types.quote_constraint._serialize_json(item))
    return out


def _deserialize_json(data: list) -> QuoteConstraintList:
    import capo_outposts.types.quote_constraint

    out: QuoteConstraintList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.quote_constraint._deserialize_json(item))
    return out
