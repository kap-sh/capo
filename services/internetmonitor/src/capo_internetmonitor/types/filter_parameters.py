"""Generated from Smithy shape ``com.amazonaws.internetmonitor#FilterParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_internetmonitor.types.filter_parameter

FilterParameters: TypeAlias = list[
    "capo_internetmonitor.types.filter_parameter.FilterParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterParameters) -> list:
    import capo_internetmonitor.types.filter_parameter

    out: list = []
    for item in value:
        out.append(capo_internetmonitor.types.filter_parameter._serialize_json(item))
    return out
