"""Generated from Smithy shape ``com.amazonaws.inspector2#GetCodeSecurityScanConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_inspector2.types.code_security_scan_configuration
    import capo_inspector2.types.configuration_level
    import capo_inspector2.types.scan_configuration_arn
    import capo_inspector2.types.scan_configuration_name
    import capo_inspector2.types.scope_settings
    import capo_inspector2.types.tag_map


class GetCodeSecurityScanConfigurationResponse(TypedDict, closed=True):
    scan_configuration_arn: NotRequired[
        "capo_inspector2.types.scan_configuration_arn.ScanConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the scan configuration.</p>"""
    name: NotRequired[
        "capo_inspector2.types.scan_configuration_name.ScanConfigurationName"
    ]
    """<p>The name of the scan configuration.</p>"""
    configuration: NotRequired[
        "capo_inspector2.types.code_security_scan_configuration.CodeSecurityScanConfiguration"
    ]
    """<p>The configuration settings for the code security scan.</p>"""
    level: NotRequired["capo_inspector2.types.configuration_level.ConfigurationLevel"]
    """<p>The security level for the scan configuration.</p>"""
    scope_settings: NotRequired["capo_inspector2.types.scope_settings.ScopeSettings"]
    """<p>The scope settings that define which repositories will be scanned. If the <code>ScopeSetting</code> parameter is <code>ALL</code> the scan configuration applies to all existing and future projects imported into Amazon Inspector.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the scan configuration was created.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the scan configuration was last updated.</p>"""
    tags: NotRequired["capo_inspector2.types.tag_map.TagMap"]
    """<p>The tags associated with the scan configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCodeSecurityScanConfigurationResponse:
    out: GetCodeSecurityScanConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("scanConfigurationArn") is not None:
        out["scan_configuration_arn"] = data["scanConfigurationArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("configuration") is not None:
        import capo_inspector2.types.code_security_scan_configuration

        out["configuration"] = (
            capo_inspector2.types.code_security_scan_configuration._deserialize_json(
                data["configuration"]
            )
        )
    if data.get("level") is not None:
        import capo_inspector2.types.configuration_level

        out["level"] = capo_inspector2.types.configuration_level._deserialize_json(
            data["level"]
        )
    if data.get("scopeSettings") is not None:
        import capo_inspector2.types.scope_settings

        out["scope_settings"] = capo_inspector2.types.scope_settings._deserialize_json(
            data["scopeSettings"]
        )
    if data.get("createdAt") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["created_at"] = capo_inspector2.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["last_updated_at"] = (
            capo_inspector2.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedAt"]
            )
        )
    if data.get("tags") is not None:
        import capo_inspector2.types.tag_map

        out["tags"] = capo_inspector2.types.tag_map._deserialize_json(data["tags"])
    return out
