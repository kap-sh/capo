"""Generated from Smithy shape ``com.amazonaws.cognitosync#RecordPatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_sync.types.record_patch

RecordPatchList: TypeAlias = list["capo_cognito_sync.types.record_patch.RecordPatch"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordPatchList) -> list:
    import capo_cognito_sync.types.record_patch

    out: list = []
    for item in value:
        out.append(capo_cognito_sync.types.record_patch._serialize_json(item))
    return out
