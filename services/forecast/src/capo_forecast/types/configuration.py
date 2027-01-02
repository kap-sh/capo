"""Generated from Smithy shape ``com.amazonaws.forecast#Configuration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.name
    import capo_forecast.types.values

Configuration: TypeAlias = dict[
    "capo_forecast.types.name.Name", "capo_forecast.types.values.Values"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Configuration) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_forecast.types.values

        out[key] = capo_forecast.types.values._serialize_aws_json_1_1(value)
    return out


def _deserialize_aws_json_1_1(data: dict) -> Configuration:
    out: Configuration = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_forecast.types.values

        out[key] = capo_forecast.types.values._deserialize_aws_json_1_1(value)
    return out
