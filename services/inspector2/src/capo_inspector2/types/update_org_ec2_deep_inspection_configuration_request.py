"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateOrgEc2DeepInspectionConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.path_list


class UpdateOrgEc2DeepInspectionConfigurationRequest(TypedDict, closed=True):
    org_package_paths: "capo_inspector2.types.path_list.PathList"
    """<p>The Amazon Inspector deep inspection custom paths you are adding for your organization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateOrgEc2DeepInspectionConfigurationRequest) -> dict:
    out: dict = {}
    import capo_inspector2.types.path_list

    out["orgPackagePaths"] = capo_inspector2.types.path_list._serialize_json(
        value["org_package_paths"]
    )
    return out
