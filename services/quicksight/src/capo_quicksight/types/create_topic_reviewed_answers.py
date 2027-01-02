"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateTopicReviewedAnswers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.create_topic_reviewed_answer

CreateTopicReviewedAnswers: TypeAlias = list[
    "capo_quicksight.types.create_topic_reviewed_answer.CreateTopicReviewedAnswer"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTopicReviewedAnswers) -> list:
    import capo_quicksight.types.create_topic_reviewed_answer

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.create_topic_reviewed_answer._serialize_json(item)
        )
    return out


def _redact_sensitive(value: CreateTopicReviewedAnswers) -> list[Any]:
    import capo_quicksight.types.create_topic_reviewed_answer

    return [
        capo_quicksight.types.create_topic_reviewed_answer._redact_sensitive(item)
        for item in value
    ]
