"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarDifference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.difference_status
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.pillar_name
    import capo_wellarchitected.types.question_differences


class PillarDifference(TypedDict, closed=True):
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    pillar_name: NotRequired["capo_wellarchitected.types.pillar_name.PillarName"]
    difference_status: NotRequired[
        "capo_wellarchitected.types.difference_status.DifferenceStatus"
    ]
    """<p>Indicates the type of change to the pillar.</p>"""
    question_differences: NotRequired[
        "capo_wellarchitected.types.question_differences.QuestionDifferences"
    ]
    """<p>List of question differences.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PillarDifference:
    out: PillarDifference = {}  # type: ignore[typeddict-item]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("PillarName") is not None:
        out["pillar_name"] = data["PillarName"]
    if data.get("DifferenceStatus") is not None:
        import capo_wellarchitected.types.difference_status

        out["difference_status"] = (
            capo_wellarchitected.types.difference_status._deserialize_json(
                data["DifferenceStatus"]
            )
        )
    if data.get("QuestionDifferences") is not None:
        import capo_wellarchitected.types.question_differences

        out["question_differences"] = (
            capo_wellarchitected.types.question_differences._deserialize_json(
                data["QuestionDifferences"]
            )
        )
    return out
