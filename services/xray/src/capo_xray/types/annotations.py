"""Generated from Smithy shape ``com.amazonaws.xray#Annotations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.annotation_key
    import capo_xray.types.values_with_service_ids

Annotations: TypeAlias = dict[
    "capo_xray.types.annotation_key.AnnotationKey",
    "capo_xray.types.values_with_service_ids.ValuesWithServiceIds",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Annotations:
    out: Annotations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_xray.types.values_with_service_ids

        out[key] = capo_xray.types.values_with_service_ids._deserialize_json(value)
    return out
