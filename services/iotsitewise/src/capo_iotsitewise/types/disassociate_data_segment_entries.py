"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DisassociateDataSegmentEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.disassociate_data_segment_entry

DisassociateDataSegmentEntries: TypeAlias = list[
    "capo_iotsitewise.types.disassociate_data_segment_entry.DisassociateDataSegmentEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateDataSegmentEntries) -> list:
    import capo_iotsitewise.types.disassociate_data_segment_entry

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.disassociate_data_segment_entry._serialize_json(item)
        )
    return out
