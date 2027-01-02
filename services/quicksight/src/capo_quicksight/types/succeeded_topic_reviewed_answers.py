"""Generated from Smithy shape ``com.amazonaws.quicksight#SucceededTopicReviewedAnswers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.succeeded_topic_reviewed_answer

SucceededTopicReviewedAnswers: TypeAlias = list[
    "capo_quicksight.types.succeeded_topic_reviewed_answer.SucceededTopicReviewedAnswer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SucceededTopicReviewedAnswers:
    import capo_quicksight.types.succeeded_topic_reviewed_answer

    out: SucceededTopicReviewedAnswers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.succeeded_topic_reviewed_answer._deserialize_json(
                item
            )
        )
    return out
