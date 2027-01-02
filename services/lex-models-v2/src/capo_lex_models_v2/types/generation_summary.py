"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#GenerationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.generation_status
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.timestamp


class GenerationSummary(TypedDict, closed=True):
    generation_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the generation request.</p>"""
    generation_status: NotRequired[
        "capo_lex_models_v2.types.generation_status.GenerationStatus"
    ]
    """<p>The status of the generation request.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the generation request was made.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the generation request was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerationSummary:
    out: GenerationSummary = {}  # type: ignore[typeddict-item]
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    if data.get("generationStatus") is not None:
        import capo_lex_models_v2.types.generation_status

        out["generation_status"] = (
            capo_lex_models_v2.types.generation_status._deserialize_json(
                data["generationStatus"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    return out
