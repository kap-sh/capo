"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchUpdateCaseIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.batch_update_case_identifier

BatchUpdateCaseIdentifierList: TypeAlias = list[
    "capo_connectcases.types.batch_update_case_identifier.BatchUpdateCaseIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateCaseIdentifierList) -> list:
    import capo_connectcases.types.batch_update_case_identifier

    out: list = []
    for item in value:
        out.append(
            capo_connectcases.types.batch_update_case_identifier._serialize_json(item)
        )
    return out
