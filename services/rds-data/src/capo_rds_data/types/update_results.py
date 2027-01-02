"""Generated from Smithy shape ``com.amazonaws.rdsdata#UpdateResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.update_result

UpdateResults: TypeAlias = list["capo_rds_data.types.update_result.UpdateResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpdateResults:
    import capo_rds_data.types.update_result

    out: UpdateResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.update_result._deserialize_json(item))
    return out
