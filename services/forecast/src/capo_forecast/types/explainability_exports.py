"""Generated from Smithy shape ``com.amazonaws.forecast#ExplainabilityExports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.explainability_export_summary

ExplainabilityExports: TypeAlias = list[
    "capo_forecast.types.explainability_export_summary.ExplainabilityExportSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExplainabilityExports:
    import capo_forecast.types.explainability_export_summary

    out: ExplainabilityExports = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.explainability_export_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
