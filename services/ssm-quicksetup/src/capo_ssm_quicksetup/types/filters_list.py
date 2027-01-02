"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#FiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.filter

FiltersList: TypeAlias = list["capo_ssm_quicksetup.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FiltersList) -> list:
    import capo_ssm_quicksetup.types.filter

    out: list = []
    for item in value:
        out.append(capo_ssm_quicksetup.types.filter._serialize_json(item))
    return out
