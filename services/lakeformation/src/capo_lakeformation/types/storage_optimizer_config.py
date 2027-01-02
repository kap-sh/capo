"""Generated from Smithy shape ``com.amazonaws.lakeformation#StorageOptimizerConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.storage_optimizer_config_key
    import capo_lakeformation.types.storage_optimizer_config_value

StorageOptimizerConfig: TypeAlias = dict[
    "capo_lakeformation.types.storage_optimizer_config_key.StorageOptimizerConfigKey",
    "capo_lakeformation.types.storage_optimizer_config_value.StorageOptimizerConfigValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: StorageOptimizerConfig) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> StorageOptimizerConfig:
    out: StorageOptimizerConfig = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
