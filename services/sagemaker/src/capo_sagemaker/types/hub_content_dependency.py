"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubContentDependency``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.dependency_copy_path
    import capo_sagemaker.types.dependency_origin_path


class HubContentDependency(TypedDict, closed=True):
    dependency_origin_path: NotRequired[
        "capo_sagemaker.types.dependency_origin_path.DependencyOriginPath"
    ]
    """<p>The hub content dependency origin path.</p>"""
    dependency_copy_path: NotRequired[
        "capo_sagemaker.types.dependency_copy_path.DependencyCopyPath"
    ]
    """<p>The hub content dependency copy path.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HubContentDependency:
    out: HubContentDependency = {}  # type: ignore[typeddict-item]
    if data.get("DependencyOriginPath") is not None:
        out["dependency_origin_path"] = data["DependencyOriginPath"]
    if data.get("DependencyCopyPath") is not None:
        out["dependency_copy_path"] = data["DependencyCopyPath"]
    return out
