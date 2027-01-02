"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseAssetRulesetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_ruleset

LicenseAssetRulesetList: TypeAlias = list[
    "capo_license_manager.types.license_asset_ruleset.LicenseAssetRuleset"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseAssetRulesetList:
    import capo_license_manager.types.license_asset_ruleset

    out: LicenseAssetRulesetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_asset_ruleset._deserialize_aws_json_1_1(
                item
            )
        )
    return out
