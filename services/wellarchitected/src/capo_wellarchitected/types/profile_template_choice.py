"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileTemplateChoice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_description
    import capo_wellarchitected.types.choice_id
    import capo_wellarchitected.types.choice_title


class ProfileTemplateChoice(TypedDict, closed=True):
    choice_id: NotRequired["capo_wellarchitected.types.choice_id.ChoiceId"]
    choice_title: NotRequired["capo_wellarchitected.types.choice_title.ChoiceTitle"]
    choice_description: NotRequired[
        "capo_wellarchitected.types.choice_description.ChoiceDescription"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileTemplateChoice:
    out: ProfileTemplateChoice = {}  # type: ignore[typeddict-item]
    if data.get("ChoiceId") is not None:
        out["choice_id"] = data["ChoiceId"]
    if data.get("ChoiceTitle") is not None:
        out["choice_title"] = data["ChoiceTitle"]
    if data.get("ChoiceDescription") is not None:
        out["choice_description"] = data["ChoiceDescription"]
    return out
