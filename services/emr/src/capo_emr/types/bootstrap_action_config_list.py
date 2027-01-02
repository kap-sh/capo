"""Generated from Smithy shape ``com.amazonaws.emr#BootstrapActionConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.bootstrap_action_config

BootstrapActionConfigList: TypeAlias = list[
    "capo_emr.types.bootstrap_action_config.BootstrapActionConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BootstrapActionConfigList) -> list:
    import capo_emr.types.bootstrap_action_config

    out: list = []
    for item in value:
        out.append(capo_emr.types.bootstrap_action_config._serialize_aws_json_1_1(item))
    return out
