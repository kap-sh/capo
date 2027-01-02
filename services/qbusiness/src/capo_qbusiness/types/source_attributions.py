"""Generated from Smithy shape ``com.amazonaws.qbusiness#SourceAttributions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.source_attribution

SourceAttributions: TypeAlias = list[
    "capo_qbusiness.types.source_attribution.SourceAttribution | None"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceAttributions:
    import capo_qbusiness.types.source_attribution

    out: SourceAttributions = []
    for item in data:
        if item is None:
            out.append(None)
            continue
        out.append(capo_qbusiness.types.source_attribution._deserialize_json(item))
    return out
