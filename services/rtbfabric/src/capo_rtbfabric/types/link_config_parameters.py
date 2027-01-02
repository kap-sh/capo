"""Generated from Smithy shape ``com.amazonaws.rtbfabric#LinkConfigParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_log_settings
    import capo_rtbfabric.types.link_timeout_in_millis


class LinkConfigParameters(TypedDict, closed=True):
    log_settings: NotRequired["capo_rtbfabric.types.link_log_settings.LinkLogSettings"]
    timeout_in_millis: NotRequired[
        "capo_rtbfabric.types.link_timeout_in_millis.LinkTimeoutInMillis"
    ]
    """<p>The timeout value in milliseconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LinkConfigParameters:
    out: LinkConfigParameters = {}  # type: ignore[typeddict-item]
    if data.get("logSettings") is not None:
        import capo_rtbfabric.types.link_log_settings

        out["log_settings"] = capo_rtbfabric.types.link_log_settings._deserialize_json(
            data["logSettings"]
        )
    if data.get("timeoutInMillis") is not None:
        out["timeout_in_millis"] = data["timeoutInMillis"]
    return out
