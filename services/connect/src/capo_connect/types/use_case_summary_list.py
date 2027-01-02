"""Generated from Smithy shape ``com.amazonaws.connect#UseCaseSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.use_case

UseCaseSummaryList: TypeAlias = list["capo_connect.types.use_case.UseCase"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UseCaseSummaryList:
    import capo_connect.types.use_case

    out: UseCaseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.use_case._deserialize_json(item))
    return out
