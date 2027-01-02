"""Generated from Smithy shape ``com.amazonaws.guardduty#InvestigationIndicators``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.investigation_indicator

InvestigationIndicators: TypeAlias = list[
    "capo_guardduty.types.investigation_indicator.InvestigationIndicator"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvestigationIndicators:
    import capo_guardduty.types.investigation_indicator

    out: InvestigationIndicators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.investigation_indicator._deserialize_json(item))
    return out


def _redact_sensitive(value: InvestigationIndicators) -> list[Any]:
    import capo_guardduty.types.investigation_indicator

    return [
        capo_guardduty.types.investigation_indicator._redact_sensitive(item)
        for item in value
    ]
