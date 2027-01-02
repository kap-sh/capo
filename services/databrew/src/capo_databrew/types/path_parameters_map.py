"""Generated from Smithy shape ``com.amazonaws.databrew#PathParametersMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.dataset_parameter
    import capo_databrew.types.path_parameter_name

PathParametersMap: TypeAlias = dict[
    "capo_databrew.types.path_parameter_name.PathParameterName",
    "capo_databrew.types.dataset_parameter.DatasetParameter",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: PathParametersMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_databrew.types.dataset_parameter

        out[key] = capo_databrew.types.dataset_parameter._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> PathParametersMap:
    out: PathParametersMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_databrew.types.dataset_parameter

        out[key] = capo_databrew.types.dataset_parameter._deserialize_json(value)
    return out
