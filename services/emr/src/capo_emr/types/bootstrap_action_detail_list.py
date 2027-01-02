"""Generated from Smithy shape ``com.amazonaws.emr#BootstrapActionDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.bootstrap_action_detail

BootstrapActionDetailList: TypeAlias = list[
    "capo_emr.types.bootstrap_action_detail.BootstrapActionDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BootstrapActionDetailList:
    import capo_emr.types.bootstrap_action_detail

    out: BootstrapActionDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.bootstrap_action_detail._deserialize_aws_json_1_1(item)
        )
    return out
