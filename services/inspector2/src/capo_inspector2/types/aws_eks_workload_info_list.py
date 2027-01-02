"""Generated from Smithy shape ``com.amazonaws.inspector2#AwsEksWorkloadInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.aws_eks_workload_info

AwsEksWorkloadInfoList: TypeAlias = list[
    "capo_inspector2.types.aws_eks_workload_info.AwsEksWorkloadInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AwsEksWorkloadInfoList:
    import capo_inspector2.types.aws_eks_workload_info

    out: AwsEksWorkloadInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.aws_eks_workload_info._deserialize_json(item))
    return out
