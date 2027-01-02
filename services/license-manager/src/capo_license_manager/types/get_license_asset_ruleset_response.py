"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetLicenseAssetRulesetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_license_manager.errors import DeserializationError

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_ruleset


class GetLicenseAssetRulesetResponse(TypedDict, closed=True):
    license_asset_ruleset: (
        "capo_license_manager.types.license_asset_ruleset.LicenseAssetRuleset"
    )
    """<p>License asset ruleset.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLicenseAssetRulesetResponse:
    out: GetLicenseAssetRulesetResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseAssetRuleset") is not None:
        import capo_license_manager.types.license_asset_ruleset

        out["license_asset_ruleset"] = (
            capo_license_manager.types.license_asset_ruleset._deserialize_aws_json_1_1(
                data["LicenseAssetRuleset"]
            )
        )
    else:
        raise DeserializationError(
            "GetLicenseAssetRulesetResponse.license_asset_ruleset required"
        )
    return out
