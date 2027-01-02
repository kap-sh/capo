"""Generated from Smithy shape ``com.amazonaws.iot#GetPackageConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.version_update_by_jobs_config


class GetPackageConfigurationResponse(TypedDict, closed=True):
    version_update_by_jobs_config: NotRequired[
        "capo_iot.types.version_update_by_jobs_config.VersionUpdateByJobsConfig"
    ]
    """<p>The version that is associated to a specific job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPackageConfigurationResponse:
    out: GetPackageConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("versionUpdateByJobsConfig") is not None:
        import capo_iot.types.version_update_by_jobs_config

        out["version_update_by_jobs_config"] = (
            capo_iot.types.version_update_by_jobs_config._deserialize_json(
                data["versionUpdateByJobsConfig"]
            )
        )
    return out
