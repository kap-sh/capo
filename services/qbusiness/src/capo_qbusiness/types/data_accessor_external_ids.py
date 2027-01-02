"""Generated from Smithy shape ``com.amazonaws.qbusiness#DataAccessorExternalIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.data_accessor_external_id

DataAccessorExternalIds: TypeAlias = list[
    "capo_qbusiness.types.data_accessor_external_id.DataAccessorExternalId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataAccessorExternalIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> DataAccessorExternalIds:
    return [item for item in data if item is not None]
