"""Generated from Smithy shape ``com.amazonaws.connect#DataSetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_set_id

DataSetIds: TypeAlias = list["capo_connect.types.data_set_id.DataSetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> DataSetIds:
    return [item for item in data if item is not None]
