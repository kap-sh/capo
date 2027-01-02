"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensShareSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_share_summary

LensShareSummaries: TypeAlias = list[
    "capo_wellarchitected.types.lens_share_summary.LensShareSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LensShareSummaries:
    import capo_wellarchitected.types.lens_share_summary

    out: LensShareSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.lens_share_summary._deserialize_json(item)
        )
    return out
