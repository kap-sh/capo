"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#FilterValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.filter_attribute_name
    import capo_personalize_runtime.types.filter_attribute_value

FilterValues: TypeAlias = dict[
    "capo_personalize_runtime.types.filter_attribute_name.FilterAttributeName",
    "capo_personalize_runtime.types.filter_attribute_value.FilterAttributeValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: FilterValues) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _redact_sensitive(value: FilterValues) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
