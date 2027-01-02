"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataForms``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.form_output

MetadataForms: TypeAlias = list["capo_datazone.types.form_output.FormOutput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetadataForms:
    import capo_datazone.types.form_output

    out: MetadataForms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.form_output._deserialize_json(item))
    return out


def _redact_sensitive(value: MetadataForms) -> list[Any]:
    import capo_datazone.types.form_output

    return [capo_datazone.types.form_output._redact_sensitive(item) for item in value]
