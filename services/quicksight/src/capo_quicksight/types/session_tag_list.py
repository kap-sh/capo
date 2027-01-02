"""Generated from Smithy shape ``com.amazonaws.quicksight#SessionTagList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.session_tag

SessionTagList: TypeAlias = list["capo_quicksight.types.session_tag.SessionTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: SessionTagList) -> list:
    import capo_quicksight.types.session_tag

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.session_tag._serialize_json(item))
    return out


def _redact_sensitive(value: SessionTagList) -> list[Any]:
    import capo_quicksight.types.session_tag

    return [capo_quicksight.types.session_tag._redact_sensitive(item) for item in value]
