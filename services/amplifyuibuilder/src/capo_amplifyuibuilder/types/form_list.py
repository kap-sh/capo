"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FormList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form

FormList: TypeAlias = list["capo_amplifyuibuilder.types.form.Form"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FormList:
    import capo_amplifyuibuilder.types.form

    out: FormList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.form._deserialize_json(item))
    return out
