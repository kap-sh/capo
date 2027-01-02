"""Generated from Smithy shape ``com.amazonaws.ssmincidents#SsmParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.ssm_parameter_values

SsmParameters: TypeAlias = dict[
    "str", "capo_ssm_incidents.types.ssm_parameter_values.SsmParameterValues"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SsmParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_ssm_incidents.types.ssm_parameter_values

        out[key] = capo_ssm_incidents.types.ssm_parameter_values._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> SsmParameters:
    out: SsmParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_ssm_incidents.types.ssm_parameter_values

        out[key] = capo_ssm_incidents.types.ssm_parameter_values._deserialize_json(
            value
        )
    return out
