"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppQuotaMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.app_quota_config
    import capo_appmonetization.types.metric_id

AppQuotaMap: TypeAlias = dict[
    "capo_appmonetization.types.metric_id.MetricId",
    "capo_appmonetization.types.app_quota_config.AppQuotaConfig",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: AppQuotaMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_appmonetization.types.app_quota_config

        out[key] = capo_appmonetization.types.app_quota_config._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> AppQuotaMap:
    out: AppQuotaMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_appmonetization.types.app_quota_config

        out[key] = capo_appmonetization.types.app_quota_config._deserialize_json(value)
    return out
