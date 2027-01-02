"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfAggregatedVariablesImpactExplanations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.aggregated_variables_impact_explanation

ListOfAggregatedVariablesImpactExplanations: TypeAlias = list[
    "capo_frauddetector.types.aggregated_variables_impact_explanation.AggregatedVariablesImpactExplanation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> ListOfAggregatedVariablesImpactExplanations:
    import capo_frauddetector.types.aggregated_variables_impact_explanation

    out: ListOfAggregatedVariablesImpactExplanations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.aggregated_variables_impact_explanation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
