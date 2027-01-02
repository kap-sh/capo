"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateEc2DeepInspectionConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.path_list


class UpdateEc2DeepInspectionConfigurationRequest(TypedDict, closed=True):
    activate_deep_inspection: NotRequired["bool"]
    """<p>Specify <code>TRUE</code> to activate Amazon Inspector deep inspection in your account, or <code>FALSE</code> to deactivate. Member accounts in an organization cannot deactivate deep inspection, instead the delegated administrator for the organization can deactivate a member account using <a href="https://docs.aws.amazon.com/inspector/v2/APIReference/API_BatchUpdateMemberEc2DeepInspectionStatus.html">BatchUpdateMemberEc2DeepInspectionStatus</a>.</p>"""
    package_paths: NotRequired["capo_inspector2.types.path_list.PathList"]
    """<p>The Amazon Inspector deep inspection custom paths you are adding for your account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateEc2DeepInspectionConfigurationRequest) -> dict:
    out: dict = {}
    if "activate_deep_inspection" in value:
        out["activateDeepInspection"] = value["activate_deep_inspection"]
    if "package_paths" in value:
        import capo_inspector2.types.path_list

        out["packagePaths"] = capo_inspector2.types.path_list._serialize_json(
            value["package_paths"]
        )
    return out
