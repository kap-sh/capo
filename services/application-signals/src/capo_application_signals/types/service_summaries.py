"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_summary

ServiceSummaries: TypeAlias = list[
    "capo_application_signals.types.service_summary.ServiceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceSummaries:
    import capo_application_signals.types.service_summary

    out: ServiceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_summary._deserialize_json(item)
        )
    return out
