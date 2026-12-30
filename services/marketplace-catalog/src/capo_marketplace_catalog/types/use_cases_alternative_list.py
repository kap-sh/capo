"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#UseCasesAlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.use_cases_alternative

UseCasesAlternativeList: TypeAlias = list[
    "capo_marketplace_catalog.types.use_cases_alternative.UseCasesAlternative"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UseCasesAlternativeList:
    import capo_marketplace_catalog.types.use_cases_alternative

    out: UseCasesAlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.use_cases_alternative.deserialize_json(item)
        )
    return out
