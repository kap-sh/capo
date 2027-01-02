"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AssociatedTranscriptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.associated_transcript

AssociatedTranscriptList: TypeAlias = list[
    "capo_lex_models_v2.types.associated_transcript.AssociatedTranscript"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedTranscriptList:
    import capo_lex_models_v2.types.associated_transcript

    out: AssociatedTranscriptList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.associated_transcript._deserialize_json(item)
        )
    return out
