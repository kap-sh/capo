"""Generated from Smithy shape ``com.amazonaws.securityhub#AzureUpdateConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.azure_region_list
    import capo_securityhub.types.azure_scope_configuration


class AzureUpdateConfiguration(TypedDict, closed=True):
    scope_configuration: NotRequired[
        "capo_securityhub.types.azure_scope_configuration.AzureScopeConfiguration"
    ]
    """<p>The updated scope configuration.</p>"""
    azure_regions: NotRequired[
        "capo_securityhub.types.azure_region_list.AzureRegionList"
    ]
    """<p>The updated list of Azure regions to monitor.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AzureUpdateConfiguration) -> dict:
    out: dict = {}
    if "scope_configuration" in value:
        import capo_securityhub.types.azure_scope_configuration

        out["ScopeConfiguration"] = (
            capo_securityhub.types.azure_scope_configuration._serialize_json(
                value["scope_configuration"]
            )
        )
    if "azure_regions" in value:
        import capo_securityhub.types.azure_region_list

        out["AzureRegions"] = capo_securityhub.types.azure_region_list._serialize_json(
            value["azure_regions"]
        )
    return out
