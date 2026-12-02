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
def serialize_json(value: LinkConfigParameters) -> dict:
    out: dict = {}
    if "log_settings" in value:
        import capo_rtbfabric.types.link_log_settings

        out["logSettings"] = capo_rtbfabric.types.link_log_settings.serialize_json(
            value["log_settings"]
        )
    if "timeout_in_millis" in value:
        out["timeoutInMillis"] = value["timeout_in_millis"]
    return out


def deserialize_json(data: dict) -> LinkConfigParameters:
    out: LinkConfigParameters = {}  # type: ignore[typeddict-item]
    if data.get("logSettings") is not None:
        import capo_rtbfabric.types.link_log_settings

        out["log_settings"] = capo_rtbfabric.types.link_log_settings.deserialize_json(
            data["logSettings"]
        )
    if data.get("timeoutInMillis") is not None:
        out["timeout_in_millis"] = data["timeoutInMillis"]
    return out
