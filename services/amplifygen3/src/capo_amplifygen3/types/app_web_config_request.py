"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppWebConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_build_config_request


class AppWebConfigRequest(TypedDict, closed=True):
    build_config: NotRequired[
        "capo_amplifygen3.types.app_build_config_request.AppBuildConfigRequest"
    ]
    """<p>The build settings.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppWebConfigRequest) -> dict:
    out: dict = {}
    if "build_config" in value:
        import capo_amplifygen3.types.app_build_config_request

        out["BuildConfig"] = (
            capo_amplifygen3.types.app_build_config_request.serialize_json(
                value["build_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> AppWebConfigRequest:
    out: AppWebConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("BuildConfig") is not None:
        import capo_amplifygen3.types.app_build_config_request

        out["build_config"] = (
            capo_amplifygen3.types.app_build_config_request.deserialize_json(
                data["BuildConfig"]
            )
        )
    return out
