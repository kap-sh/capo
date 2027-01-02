"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FilterConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.filter

FilterConfiguration: TypeAlias = list["capo_rtbfabric.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterConfiguration) -> list:
    import capo_rtbfabric.types.filter

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FilterConfiguration:
    import capo_rtbfabric.types.filter

    out: FilterConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.filter._deserialize_json(item))
    return out
