"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.eks_role_access_entries


class ClusterMetadata(TypedDict, closed=True):
    failure_message: NotRequired["str"]
    """<p>An error message describing why the cluster level operation (such as creating, updating, or deleting) failed.</p>"""
    eks_role_access_entries: NotRequired[
        "capo_sagemaker.types.eks_role_access_entries.EksRoleAccessEntries"
    ]
    """<p>A list of Amazon EKS IAM role ARNs associated with the cluster. This is created by HyperPod on your behalf and only applies for EKS orchestrated clusters.</p>"""
    slr_access_entry: NotRequired["str"]
    """<p>The Service-Linked Role (SLR) associated with the cluster. This is created by HyperPod on your behalf and only applies for EKS orchestrated clusters.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterMetadata:
    out: ClusterMetadata = {}  # type: ignore[typeddict-item]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("EksRoleAccessEntries") is not None:
        import capo_sagemaker.types.eks_role_access_entries

        out["eks_role_access_entries"] = (
            capo_sagemaker.types.eks_role_access_entries._deserialize_aws_json_1_1(
                data["EksRoleAccessEntries"]
            )
        )
    if data.get("SlrAccessEntry") is not None:
        out["slr_access_entry"] = data["SlrAccessEntry"]
    return out
