"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfWriteTreatmentResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.write_treatment_resource

ListOfWriteTreatmentResource: TypeAlias = list[
    "capo_pinpoint.types.write_treatment_resource.WriteTreatmentResource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfWriteTreatmentResource) -> list:
    import capo_pinpoint.types.write_treatment_resource

    out: list = []
    for item in value:
        out.append(capo_pinpoint.types.write_treatment_resource._serialize_json(item))
    return out
