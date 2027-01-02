"""Generated from Smithy shape ``com.amazonaws.appconfig#TreatmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.treatment

TreatmentList: TypeAlias = list["capo_appconfig.types.treatment.Treatment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TreatmentList:
    import capo_appconfig.types.treatment

    out: TreatmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.treatment._deserialize_json(item))
    return out
