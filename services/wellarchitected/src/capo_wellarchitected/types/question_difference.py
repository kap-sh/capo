"""Generated from Smithy shape ``com.amazonaws.wellarchitected#QuestionDifference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.difference_status
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.question_title


class QuestionDifference(TypedDict, closed=True):
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    question_title: NotRequired[
        "capo_wellarchitected.types.question_title.QuestionTitle"
    ]
    difference_status: NotRequired[
        "capo_wellarchitected.types.difference_status.DifferenceStatus"
    ]
    """<p>Indicates the type of change to the question.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuestionDifference:
    out: QuestionDifference = {}  # type: ignore[typeddict-item]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("QuestionTitle") is not None:
        out["question_title"] = data["QuestionTitle"]
    if data.get("DifferenceStatus") is not None:
        import capo_wellarchitected.types.difference_status

        out["difference_status"] = (
            capo_wellarchitected.types.difference_status._deserialize_json(
                data["DifferenceStatus"]
            )
        )
    return out
