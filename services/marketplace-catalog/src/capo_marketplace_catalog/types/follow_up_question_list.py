"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FollowUpQuestionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.follow_up_question

FollowUpQuestionList: TypeAlias = list[
    "capo_marketplace_catalog.types.follow_up_question.FollowUpQuestion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FollowUpQuestionList:
    import capo_marketplace_catalog.types.follow_up_question

    out: FollowUpQuestionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.follow_up_question._deserialize_json(item)
        )
    return out
