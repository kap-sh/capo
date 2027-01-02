"""Generated from Smithy shape ``com.amazonaws.ssmincidents#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.filter

FilterList: TypeAlias = list["capo_ssm_incidents.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_ssm_incidents.types.filter

    out: list = []
    for item in value:
        out.append(capo_ssm_incidents.types.filter._serialize_json(item))
    return out
