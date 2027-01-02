"""Generated from Smithy shape ``com.amazonaws.kendra#SuggestableConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.suggestable_config

SuggestableConfigList: TypeAlias = list[
    "capo_kendra.types.suggestable_config.SuggestableConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuggestableConfigList) -> list:
    import capo_kendra.types.suggestable_config

    out: list = []
    for item in value:
        out.append(capo_kendra.types.suggestable_config._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SuggestableConfigList:
    import capo_kendra.types.suggestable_config

    out: SuggestableConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.suggestable_config._deserialize_aws_json_1_1(item))
    return out
