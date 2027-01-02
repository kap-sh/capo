"""Generated from Smithy shape ``com.amazonaws.lambda#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.filter

FilterList: TypeAlias = list["capo_lambda.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_lambda.types.filter

    out: list = []
    for item in value:
        out.append(capo_lambda.types.filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FilterList:
    import capo_lambda.types.filter

    out: FilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.filter._deserialize_json(item))
    return out
