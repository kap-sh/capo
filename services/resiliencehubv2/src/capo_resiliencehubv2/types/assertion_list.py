"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AssertionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.assertion

AssertionList: TypeAlias = list["capo_resiliencehubv2.types.assertion.Assertion"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssertionList:
    import capo_resiliencehubv2.types.assertion

    out: AssertionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.assertion._deserialize_json(item))
    return out
