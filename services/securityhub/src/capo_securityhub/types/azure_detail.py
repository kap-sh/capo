"""Generated from Smithy shape ``com.amazonaws.securityhub#AzureDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.azure_region_list
    import capo_securityhub.types.azure_scope_configuration
    import capo_securityhub.types.non_empty_string


class AzureDetail(TypedDict, closed=True):
    aws_config_connector_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the multi-cloud configuration connector used to establish the connection to Azure.</p>"""
    scope_configuration: NotRequired[
        "capo_securityhub.types.azure_scope_configuration.AzureScopeConfiguration"
    ]
    """<p>The scope configuration that defines which Azure resources are monitored.</p>"""
    azure_regions: NotRequired[
        "capo_securityhub.types.azure_region_list.AzureRegionList"
    ]
    """<p>The list of Azure regions being monitored.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AzureDetail:
    out: AzureDetail = {}  # type: ignore[typeddict-item]
    if data.get("AWSConfigConnectorArn") is not None:
        out["aws_config_connector_arn"] = data["AWSConfigConnectorArn"]
    if data.get("ScopeConfiguration") is not None:
        import capo_securityhub.types.azure_scope_configuration

        out["scope_configuration"] = (
            capo_securityhub.types.azure_scope_configuration._deserialize_json(
                data["ScopeConfiguration"]
            )
        )
    if data.get("AzureRegions") is not None:
        import capo_securityhub.types.azure_region_list

        out["azure_regions"] = (
            capo_securityhub.types.azure_region_list._deserialize_json(
                data["AzureRegions"]
            )
        )
    return out
