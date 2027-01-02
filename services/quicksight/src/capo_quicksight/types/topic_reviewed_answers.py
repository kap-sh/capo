"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicReviewedAnswers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.topic_reviewed_answer

TopicReviewedAnswers: TypeAlias = list[
    "capo_quicksight.types.topic_reviewed_answer.TopicReviewedAnswer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TopicReviewedAnswers:
    import capo_quicksight.types.topic_reviewed_answer

    out: TopicReviewedAnswers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.topic_reviewed_answer._deserialize_json(item))
    return out


def _redact_sensitive(value: TopicReviewedAnswers) -> list[Any]:
    import capo_quicksight.types.topic_reviewed_answer

    return [
        capo_quicksight.types.topic_reviewed_answer._redact_sensitive(item)
        for item in value
    ]
