"""Generated from Smithy shape ``com.amazonaws.amp#QueryLoggingConfigurationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amp.types.query_logging_configuration_status_code


class QueryLoggingConfigurationStatus(TypedDict, closed=True):
    status_code: "capo_amp.types.query_logging_configuration_status_code.QueryLoggingConfigurationStatusCode"
    """<p>The current status of the query logging configuration.</p>"""
    status_reason: NotRequired["str"]
    """<p>If there is a failure, the reason for the failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueryLoggingConfigurationStatus:
    out: QueryLoggingConfigurationStatus = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        out["status_code"] = data["statusCode"]
    else:
        out["status_code"] = ""
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
