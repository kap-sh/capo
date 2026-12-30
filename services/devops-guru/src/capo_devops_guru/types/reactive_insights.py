"""Generated from Smithy shape ``com.amazonaws.devopsguru#ReactiveInsights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.reactive_insight_summary

ReactiveInsights: TypeAlias = list[
    "capo_devops_guru.types.reactive_insight_summary.ReactiveInsightSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ReactiveInsights:
    import capo_devops_guru.types.reactive_insight_summary

    out: ReactiveInsights = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.reactive_insight_summary.deserialize_json(item)
        )
    return out
