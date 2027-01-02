"""Generated from Smithy shape ``com.amazonaws.lambdaweb#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_web.types.filter

FilterList: TypeAlias = list["capo_lambda_web.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_lambda_web.types.filter

    out: list = []
    for item in value:
        out.append(capo_lambda_web.types.filter._serialize_json(item))
    return out
