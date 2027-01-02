"""Generated from Smithy shape ``com.amazonaws.quicksight#InvalidTopicReviewedAnswers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.invalid_topic_reviewed_answer

InvalidTopicReviewedAnswers: TypeAlias = list[
    "capo_quicksight.types.invalid_topic_reviewed_answer.InvalidTopicReviewedAnswer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvalidTopicReviewedAnswers:
    import capo_quicksight.types.invalid_topic_reviewed_answer

    out: InvalidTopicReviewedAnswers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.invalid_topic_reviewed_answer._deserialize_json(item)
        )
    return out
