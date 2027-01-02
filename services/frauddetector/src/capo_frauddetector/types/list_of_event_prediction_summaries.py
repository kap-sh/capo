"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfEventPredictionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.event_prediction_summary

ListOfEventPredictionSummaries: TypeAlias = list[
    "capo_frauddetector.types.event_prediction_summary.EventPredictionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfEventPredictionSummaries:
    import capo_frauddetector.types.event_prediction_summary

    out: ListOfEventPredictionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.event_prediction_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
