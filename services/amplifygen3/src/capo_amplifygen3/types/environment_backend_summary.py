"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentBackendSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.database_log_config


class EnvironmentBackendSummary(TypedDict, closed=True):
    database_log_config: NotRequired[
        "capo_amplifygen3.types.database_log_config.DatabaseLogConfig"
    ]
    """<p>The delivery settings for the environment's database logs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentBackendSummary:
    out: EnvironmentBackendSummary = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseLogConfig") is not None:
        import capo_amplifygen3.types.database_log_config

        out["database_log_config"] = (
            capo_amplifygen3.types.database_log_config._deserialize_json(
                data["DatabaseLogConfig"]
            )
        )
    return out
