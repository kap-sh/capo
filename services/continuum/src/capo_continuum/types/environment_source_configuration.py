"""Generated from Smithy shape ``com.amazonaws.continuum#EnvironmentSourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_repository_sources
    import capo_continuum.types.environment_s3_sources


class EnvironmentSourceConfiguration(TypedDict, closed=True):
    s3_sources: NotRequired[
        "capo_continuum.types.environment_s3_sources.EnvironmentS3Sources"
    ]
    """<p>The s3 Sources.</p>"""
    repository_sources: NotRequired[
        "capo_continuum.types.environment_repository_sources.EnvironmentRepositorySources"
    ]
    """<p>The repository Sources.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentSourceConfiguration) -> dict:
    out: dict = {}
    if "s3_sources" in value:
        import capo_continuum.types.environment_s3_sources

        out["s3Sources"] = capo_continuum.types.environment_s3_sources._serialize_json(
            value["s3_sources"]
        )
    if "repository_sources" in value:
        import capo_continuum.types.environment_repository_sources

        out["repositorySources"] = (
            capo_continuum.types.environment_repository_sources._serialize_json(
                value["repository_sources"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EnvironmentSourceConfiguration:
    out: EnvironmentSourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("s3Sources") is not None:
        import capo_continuum.types.environment_s3_sources

        out["s3_sources"] = (
            capo_continuum.types.environment_s3_sources._deserialize_json(
                data["s3Sources"]
            )
        )
    if data.get("repositorySources") is not None:
        import capo_continuum.types.environment_repository_sources

        out["repository_sources"] = (
            capo_continuum.types.environment_repository_sources._deserialize_json(
                data["repositorySources"]
            )
        )
    return out
