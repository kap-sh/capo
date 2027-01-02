"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#FlagAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.flag_attribute_key
    import capo_appconfigcloudextension.types.flag_attribute_value

FlagAttributes: TypeAlias = dict[
    "capo_appconfigcloudextension.types.flag_attribute_key.FlagAttributeKey",
    "capo_appconfigcloudextension.types.flag_attribute_value.FlagAttributeValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlagAttributes:
    out: FlagAttributes = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_appconfigcloudextension.types.flag_attribute_value

        out[key] = (
            capo_appconfigcloudextension.types.flag_attribute_value._deserialize_aws_json_1_1(
                value
            )
        )
    return out
