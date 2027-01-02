"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#CategoriesWithMostFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.category_with_finding_num

CategoriesWithMostFindings: TypeAlias = list[
    "capo_codeguru_security.types.category_with_finding_num.CategoryWithFindingNum"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CategoriesWithMostFindings:
    import capo_codeguru_security.types.category_with_finding_num

    out: CategoriesWithMostFindings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_security.types.category_with_finding_num._deserialize_json(
                item
            )
        )
    return out
