"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfTreatmentResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.treatment_resource

ListOfTreatmentResource: TypeAlias = list[
    "capo_pinpoint.types.treatment_resource.TreatmentResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfTreatmentResource:
    import capo_pinpoint.types.treatment_resource

    out: ListOfTreatmentResource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.treatment_resource._deserialize_json(item))
    return out
