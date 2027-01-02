"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.review_template_summary

ReviewTemplates: TypeAlias = list[
    "capo_wellarchitected.types.review_template_summary.ReviewTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReviewTemplates:
    import capo_wellarchitected.types.review_template_summary

    out: ReviewTemplates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.review_template_summary._deserialize_json(item)
        )
    return out
