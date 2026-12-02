"""Generated from Smithy shape ``com.amazonaws.credentialbroker#CustomParameters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker.types.custom_parameter_key
    import capo_credentialbroker.types.custom_parameter_value

CustomParameters: TypeAlias = dict[
    "capo_credentialbroker.types.custom_parameter_key.CustomParameterKey",
    "capo_credentialbroker.types.custom_parameter_value.CustomParameterValue",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: CustomParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def deserialize_json(data: dict) -> CustomParameters:
    out: CustomParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


def redact_sensitive(value: CustomParameters) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
