"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentWebConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_log_config
    import capo_amplifygen3.types.environment_alias_config
    import capo_amplifygen3.types.skew_protection_config


class EnvironmentWebConfig(TypedDict, closed=True):
    access_log_config: NotRequired[
        "capo_amplifygen3.types.access_log_config.AccessLogConfig"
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
def serialize_json(value: EnvironmentWebConfig) -> dict:
    out: dict = {}
    if "access_log_config" in value:
        import capo_amplifygen3.types.access_log_config

        out["AccessLogConfig"] = (
            capo_amplifygen3.types.access_log_config.serialize_json(
                value["access_log_config"]
            )
        )
    if "environment_alias_config" in value:
        import capo_amplifygen3.types.environment_alias_config

        out["EnvironmentAliasConfig"] = (
            capo_amplifygen3.types.environment_alias_config.serialize_json(
                value["environment_alias_config"]
            )
        )
    if "skew_protection_config" in value:
        import capo_amplifygen3.types.skew_protection_config

        out["SkewProtectionConfig"] = (
            capo_amplifygen3.types.skew_protection_config.serialize_json(
                value["skew_protection_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> EnvironmentWebConfig:
    out: EnvironmentWebConfig = {}  # type: ignore[typeddict-item]
    if data.get("AccessLogConfig") is not None:
        import capo_amplifygen3.types.access_log_config

        out["access_log_config"] = (
            capo_amplifygen3.types.access_log_config.deserialize_json(
                data["AccessLogConfig"]
            )
        )
    if data.get("EnvironmentAliasConfig") is not None:
        import capo_amplifygen3.types.environment_alias_config

        out["environment_alias_config"] = (
            capo_amplifygen3.types.environment_alias_config.deserialize_json(
                data["EnvironmentAliasConfig"]
            )
        )
    if data.get("SkewProtectionConfig") is not None:
        import capo_amplifygen3.types.skew_protection_config

        out["skew_protection_config"] = (
            capo_amplifygen3.types.skew_protection_config.deserialize_json(
                data["SkewProtectionConfig"]
            )
        )
    return out
