"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentWebConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_log_config


class EnvironmentWebConfigSummary(TypedDict, closed=True):
    access_log_config: NotRequired[
        "capo_amplifygen3.types.access_log_config.AccessLogConfig"
    ]
    """<p>The access log delivery settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentWebConfigSummary:
    out: EnvironmentWebConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("AccessLogConfig") is not None:
        import capo_amplifygen3.types.access_log_config

        out["access_log_config"] = (
            capo_amplifygen3.types.access_log_config._deserialize_json(
                data["AccessLogConfig"]
            )
        )
    return out
