"""Generated from Smithy shape ``com.amazonaws.datazone#FormOutputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.form_output

FormOutputList: TypeAlias = list["capo_datazone.types.form_output.FormOutput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FormOutputList:
    import capo_datazone.types.form_output

    out: FormOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.form_output._deserialize_json(item))
    return out


def _redact_sensitive(value: FormOutputList) -> list[Any]:
    import capo_datazone.types.form_output

    return [capo_datazone.types.form_output._redact_sensitive(item) for item in value]
