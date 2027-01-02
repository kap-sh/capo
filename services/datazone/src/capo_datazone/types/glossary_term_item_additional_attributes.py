"""Generated from Smithy shape ``com.amazonaws.datazone#GlossaryTermItemAdditionalAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.match_rationale


class GlossaryTermItemAdditionalAttributes(TypedDict, closed=True):
    match_rationale: NotRequired["capo_datazone.types.match_rationale.MatchRationale"]
    """<p>List of rationales indicating why this item was matched by search.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GlossaryTermItemAdditionalAttributes:
    out: GlossaryTermItemAdditionalAttributes = {}  # type: ignore[typeddict-item]
    if data.get("matchRationale") is not None:
        import capo_datazone.types.match_rationale

        out["match_rationale"] = capo_datazone.types.match_rationale._deserialize_json(
            data["matchRationale"]
        )
    return out
