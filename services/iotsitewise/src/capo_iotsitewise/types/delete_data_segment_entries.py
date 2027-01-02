"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DeleteDataSegmentEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.delete_data_segment_entry

DeleteDataSegmentEntries: TypeAlias = list[
    "capo_iotsitewise.types.delete_data_segment_entry.DeleteDataSegmentEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDataSegmentEntries) -> list:
    import capo_iotsitewise.types.delete_data_segment_entry

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.delete_data_segment_entry._serialize_json(item)
        )
    return out
