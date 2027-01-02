"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentUpdateWebConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_log_config_request
    import capo_amplifygen3.types.environment_alias_config
    import capo_amplifygen3.types.skew_protection_config


class EnvironmentUpdateWebConfigRequest(TypedDict, closed=True):
    access_log_config: NotRequired[
        "capo_amplifygen3.types.access_log_config_request.AccessLogConfigRequest"
    ]
    """<p>The access log delivery settings.</p>"""
    environment_alias_config: NotRequired[
        "capo_amplifygen3.types.environment_alias_config.EnvironmentAliasConfig"
    ]
    """<p>The alias routing settings for the environment.</p>"""
    skew_protection_config: NotRequired[
        "capo_amplifygen3.types.skew_protection_config.SkewProtectionConfig"
    ]
    """<p>The version skew protection settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentUpdateWebConfigRequest) -> dict:
    out: dict = {}
    if "access_log_config" in value:
        import capo_amplifygen3.types.access_log_config_request

        out["AccessLogConfig"] = (
            capo_amplifygen3.types.access_log_config_request._serialize_json(
                value["access_log_config"]
            )
        )
    if "environment_alias_config" in value:
        import capo_amplifygen3.types.environment_alias_config

        out["EnvironmentAliasConfig"] = (
            capo_amplifygen3.types.environment_alias_config._serialize_json(
                value["environment_alias_config"]
            )
        )
    if "skew_protection_config" in value:
        import capo_amplifygen3.types.skew_protection_config

        out["SkewProtectionConfig"] = (
            capo_amplifygen3.types.skew_protection_config._serialize_json(
                value["skew_protection_config"]
            )
        )
    return out
