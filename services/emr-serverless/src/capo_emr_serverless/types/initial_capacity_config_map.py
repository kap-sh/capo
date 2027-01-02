"""Generated from Smithy shape ``com.amazonaws.emrserverless#InitialCapacityConfigMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.initial_capacity_config
    import capo_emr_serverless.types.worker_type_string

InitialCapacityConfigMap: TypeAlias = dict[
    "capo_emr_serverless.types.worker_type_string.WorkerTypeString",
    "capo_emr_serverless.types.initial_capacity_config.InitialCapacityConfig",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: InitialCapacityConfigMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_emr_serverless.types.initial_capacity_config

        out[key] = capo_emr_serverless.types.initial_capacity_config._serialize_json(
            value
        )
    return out


def _deserialize_json(data: dict) -> InitialCapacityConfigMap:
    out: InitialCapacityConfigMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_emr_serverless.types.initial_capacity_config

        out[key] = capo_emr_serverless.types.initial_capacity_config._deserialize_json(
            value
        )
    return out
