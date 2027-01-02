"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateEc2DeepInspectionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.ec2_deep_inspection_status
    import capo_inspector2.types.non_empty_string
    import capo_inspector2.types.path_list


class UpdateEc2DeepInspectionConfigurationResponse(TypedDict, closed=True):
    package_paths: NotRequired["capo_inspector2.types.path_list.PathList"]
    """<p>The current Amazon Inspector deep inspection custom paths for your account.</p>"""
    org_package_paths: NotRequired["capo_inspector2.types.path_list.PathList"]
    """<p>The current Amazon Inspector deep inspection custom paths for the organization.</p>"""
    status: NotRequired[
        "capo_inspector2.types.ec2_deep_inspection_status.Ec2DeepInspectionStatus"
    ]
    """<p>The status of Amazon Inspector deep inspection in your account.</p>"""
    error_message: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>An error message explaining why new Amazon Inspector deep inspection custom paths could not be added.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateEc2DeepInspectionConfigurationResponse:
    out: UpdateEc2DeepInspectionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("packagePaths") is not None:
        import capo_inspector2.types.path_list

        out["package_paths"] = capo_inspector2.types.path_list._deserialize_json(
            data["packagePaths"]
        )
    if data.get("orgPackagePaths") is not None:
        import capo_inspector2.types.path_list

        out["org_package_paths"] = capo_inspector2.types.path_list._deserialize_json(
            data["orgPackagePaths"]
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
