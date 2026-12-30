"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceFunctionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_function

ServiceFunctionList: TypeAlias = list[
    "capo_resiliencehubv2.types.service_function.ServiceFunction"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ServiceFunctionList:
    import capo_resiliencehubv2.types.service_function

    out: ServiceFunctionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.service_function.deserialize_json(item))
    return out
