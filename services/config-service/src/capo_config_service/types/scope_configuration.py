"""Generated from Smithy shape ``com.amazonaws.configservice#ScopeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.boolean
    import capo_config_service.types.included_regions
    import capo_config_service.types.scope_type
    import capo_config_service.types.scope_values


class ScopeConfiguration(TypedDict, closed=True):
    scope_type: "capo_config_service.types.scope_type.ScopeType"
    """<p>The type of scope for the third-party cloud resources. Valid values include:</p> <ul> <li> <p> <code>tenant</code> – Applies to all resources in an Azure tenant</p> </li> <li> <p> <code>subscription</code> – Applies to resources in the Azure subscriptions you specify</p> </li> <li> <p> <code>organization</code> – Applies to all resources in a Google Cloud organization</p> </li> <li> <p> <code>project</code> – Applies to resources in the Google Cloud projects you specify</p> </li> </ul>"""
    scope_values: NotRequired["capo_config_service.types.scope_values.ScopeValues"]
    """<p>The list of specific scope values for the third-party cloud resources. For example, a list of Azure subscription IDs, or a list of Google Cloud project IDs. Don't specify <code>scopeValues</code> when <code>scopeType</code> is <code>tenant</code> or <code>organization</code>.</p>"""
    all_regions: "capo_config_service.types.boolean.Boolean"
    """<p>Specifies whether to record resources from all supported regions for the third-party cloud service provider.</p>"""
    included_regions: NotRequired[
        "capo_config_service.types.included_regions.IncludedRegions"
    ]
    """<p>The list of regions from the third-party cloud service provider to include when recording resources. Used when <code>allRegions</code> is set to <code>false</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScopeConfiguration) -> dict:
    out: dict = {}
    out["scopeType"] = value["scope_type"]
    if "scope_values" in value:
        import capo_config_service.types.scope_values

        out["scopeValues"] = (
            capo_config_service.types.scope_values._serialize_aws_json_1_1(
                value["scope_values"]
            )
        )
    out["allRegions"] = value.get("all_regions", False)
    if "included_regions" in value:
        import capo_config_service.types.included_regions

        out["includedRegions"] = (
            capo_config_service.types.included_regions._serialize_aws_json_1_1(
                value["included_regions"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ScopeConfiguration:
    out: ScopeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("scopeType") is not None:
        out["scope_type"] = data["scopeType"]
    else:
        out["scope_type"] = ""
    if data.get("scopeValues") is not None:
        import capo_config_service.types.scope_values

        out["scope_values"] = (
            capo_config_service.types.scope_values._deserialize_aws_json_1_1(
                data["scopeValues"]
            )
        )
    if data.get("allRegions") is not None:
        out["all_regions"] = data["allRegions"]
    else:
        out["all_regions"] = False
    if data.get("includedRegions") is not None:
        import capo_config_service.types.included_regions

        out["included_regions"] = (
            capo_config_service.types.included_regions._deserialize_aws_json_1_1(
                data["includedRegions"]
            )
        )
    return out
