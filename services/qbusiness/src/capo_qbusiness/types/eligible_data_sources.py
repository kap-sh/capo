"""Generated from Smithy shape ``com.amazonaws.qbusiness#EligibleDataSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.eligible_data_source

EligibleDataSources: TypeAlias = list[
    "capo_qbusiness.types.eligible_data_source.EligibleDataSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EligibleDataSources) -> list:
    import capo_qbusiness.types.eligible_data_source

    out: list = []
    for item in value:
        out.append(capo_qbusiness.types.eligible_data_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EligibleDataSources:
    import capo_qbusiness.types.eligible_data_source

    out: EligibleDataSources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.eligible_data_source._deserialize_json(item))
    return out
