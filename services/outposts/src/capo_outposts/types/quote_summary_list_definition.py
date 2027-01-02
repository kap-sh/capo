"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteSummaryListDefinition``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.quote_summary

QuoteSummaryListDefinition: TypeAlias = list[
    "capo_outposts.types.quote_summary.QuoteSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuoteSummaryListDefinition:
    import capo_outposts.types.quote_summary

    out: QuoteSummaryListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.quote_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: QuoteSummaryListDefinition) -> list[Any]:
    import capo_outposts.types.quote_summary

    return [capo_outposts.types.quote_summary._redact_sensitive(item) for item in value]
