"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppWebConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_build_config


class AppWebConfig(TypedDict, closed=True):
    build_config: "capo_amplifygen3.types.app_build_config.AppBuildConfig"
    """<p>The build settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppWebConfig:
    out: AppWebConfig = {}  # type: ignore[typeddict-item]
    if data.get("BuildConfig") is not None:
        import capo_amplifygen3.types.app_build_config

        out["build_config"] = capo_amplifygen3.types.app_build_config._deserialize_json(
            data["BuildConfig"]
        )
    else:
        raise DeserializationError("AppWebConfig.build_config required")
    return out
