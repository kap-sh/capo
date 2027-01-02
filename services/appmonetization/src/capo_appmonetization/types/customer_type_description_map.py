"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomerTypeDescriptionMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.customer_type_name
    import capo_appmonetization.types.sensitive_assumption_text

CustomerTypeDescriptionMap: TypeAlias = dict[
    "capo_appmonetization.types.customer_type_name.CustomerTypeName",
    "capo_appmonetization.types.sensitive_assumption_text.SensitiveAssumptionText",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CustomerTypeDescriptionMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _redact_sensitive(value: CustomerTypeDescriptionMap) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
