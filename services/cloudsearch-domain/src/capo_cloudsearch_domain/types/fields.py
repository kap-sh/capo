"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#Fields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.field_value
    import capo_cloudsearch_domain.types.string

Fields: TypeAlias = dict[
    "capo_cloudsearch_domain.types.string.String",
    "capo_cloudsearch_domain.types.field_value.FieldValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Fields:
    out: Fields = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudsearch_domain.types.field_value

        out[key] = capo_cloudsearch_domain.types.field_value._deserialize_json(value)
    return out
