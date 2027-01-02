"""Generated from Smithy shape ``com.amazonaws.pcs#JobSubmitPluginList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.job_submit_plugin

JobSubmitPluginList: TypeAlias = list[
    "capo_pcs.types.job_submit_plugin.JobSubmitPlugin"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: JobSubmitPluginList) -> list:
    import capo_pcs.types.job_submit_plugin

    out: list = []
    for item in value:
        out.append(capo_pcs.types.job_submit_plugin._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> JobSubmitPluginList:
    import capo_pcs.types.job_submit_plugin

    out: JobSubmitPluginList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pcs.types.job_submit_plugin._deserialize_aws_json_1_0(item))
    return out
