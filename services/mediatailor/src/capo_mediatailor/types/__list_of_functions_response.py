"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfFunctionsResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.function

__listOfFunctionsResponse: TypeAlias = list["capo_mediatailor.types.function.Function"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfFunctionsResponse:
    import capo_mediatailor.types.function

    out: __listOfFunctionsResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.function._deserialize_json(item))
    return out
