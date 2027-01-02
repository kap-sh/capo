"""Generated from Smithy shape ``com.amazonaws.quicksight#SucceededTopicReviewedAnswer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.answer_id


class SucceededTopicReviewedAnswer(TypedDict, closed=True):
    answer_id: NotRequired["capo_quicksight.types.answer_id.AnswerId"]
    """<p>The answer ID for the <code>SucceededTopicReviewedAnswer</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SucceededTopicReviewedAnswer:
    out: SucceededTopicReviewedAnswer = {}  # type: ignore[typeddict-item]
    if data.get("AnswerId") is not None:
        out["answer_id"] = data["AnswerId"]
    return out
