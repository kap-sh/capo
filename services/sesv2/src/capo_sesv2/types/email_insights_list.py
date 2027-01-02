"""Generated from Smithy shape ``com.amazonaws.sesv2#EmailInsightsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.email_insights

EmailInsightsList: TypeAlias = list["capo_sesv2.types.email_insights.EmailInsights"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EmailInsightsList:
    import capo_sesv2.types.email_insights

    out: EmailInsightsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.email_insights._deserialize_json(item))
    return out


def _redact_sensitive(value: EmailInsightsList) -> list[Any]:
    import capo_sesv2.types.email_insights

    return [capo_sesv2.types.email_insights._redact_sensitive(item) for item in value]
