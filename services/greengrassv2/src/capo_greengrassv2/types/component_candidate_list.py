"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentCandidateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.component_candidate

ComponentCandidateList: TypeAlias = list[
    "capo_greengrassv2.types.component_candidate.ComponentCandidate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentCandidateList) -> list:
    import capo_greengrassv2.types.component_candidate

    out: list = []
    for item in value:
        out.append(capo_greengrassv2.types.component_candidate._serialize_json(item))
    return out
