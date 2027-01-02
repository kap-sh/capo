"""Generated from Smithy shape ``com.amazonaws.forecast#Explainabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.explainability_summary

Explainabilities: TypeAlias = list[
    "capo_forecast.types.explainability_summary.ExplainabilitySummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Explainabilities:
    import capo_forecast.types.explainability_summary

    out: Explainabilities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.explainability_summary._deserialize_aws_json_1_1(item)
        )
    return out
