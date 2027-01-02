"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseAssetRulesetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_ruleset_list
    import capo_license_manager.types.string


class ListLicenseAssetRulesetsResponse(TypedDict, closed=True):
    license_asset_rulesets: NotRequired[
        "capo_license_manager.types.license_asset_ruleset_list.LicenseAssetRulesetList"
    ]
    """<p>License asset rulesets.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLicenseAssetRulesetsResponse:
    out: ListLicenseAssetRulesetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseAssetRulesets") is not None:
        import capo_license_manager.types.license_asset_ruleset_list

        out["license_asset_rulesets"] = (
            capo_license_manager.types.license_asset_ruleset_list._deserialize_aws_json_1_1(
                data["LicenseAssetRulesets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
