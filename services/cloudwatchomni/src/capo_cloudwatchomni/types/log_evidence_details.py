"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LogEvidenceDetails``."""

from typing_extensions import NotRequired, TypedDict


class LogEvidenceDetails(TypedDict, closed=True):
    status_class: NotRequired["str"]
    """The class of HTTP status code a status-code anomaly counted: "1xx" through "5xx". Open-ended — treat an unrecognized value as opaque rather than failing."""
    status_code_field: NotRequired["str"]
    """The name of the log field the status codes were read from."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LogEvidenceDetails:
    out: LogEvidenceDetails = {}  # type: ignore[typeddict-item]
    if data.get("statusClass") is not None:
        out["status_class"] = data["statusClass"]
    if data.get("statusCodeField") is not None:
        out["status_code_field"] = data["statusCodeField"]
    return out
