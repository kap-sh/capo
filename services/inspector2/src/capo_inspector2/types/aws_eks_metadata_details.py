"""Generated from Smithy shape ``com.amazonaws.inspector2#AwsEksMetadataDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.aws_eks_workload_info_list


class AwsEksMetadataDetails(TypedDict, closed=True):
    namespace: NotRequired["str"]
    """<p>The namespace for an Amazon EKS cluster.</p>"""
    workload_info_list: NotRequired[
        "capo_inspector2.types.aws_eks_workload_info_list.AwsEksWorkloadInfoList"
    ]
    """<p>The list of workloads.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AwsEksMetadataDetails:
    out: AwsEksMetadataDetails = {}  # type: ignore[typeddict-item]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("workloadInfoList") is not None:
        import capo_inspector2.types.aws_eks_workload_info_list

        out["workload_info_list"] = (
            capo_inspector2.types.aws_eks_workload_info_list._deserialize_json(
                data["workloadInfoList"]
            )
        )
    return out
