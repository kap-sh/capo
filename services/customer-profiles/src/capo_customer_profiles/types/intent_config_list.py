"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_config

IntentConfigList: TypeAlias = list[
    "capo_customer_profiles.types.intent_config.IntentConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentConfigList) -> list:
    import capo_customer_profiles.types.intent_config

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.intent_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> IntentConfigList:
    import capo_customer_profiles.types.intent_config

    out: IntentConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.intent_config._deserialize_json(item))
    return out
