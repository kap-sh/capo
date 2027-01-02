"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#WAFLoggingParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.logging_filter
    import capo_observabilityadmin.types.redacted_fields
    import capo_observabilityadmin.types.waf_log_type


class WAFLoggingParameters(TypedDict, closed=True):
    redacted_fields: NotRequired[
        "capo_observabilityadmin.types.redacted_fields.RedactedFields"
    ]
    """<p> The fields to redact from WAF logs to protect sensitive information. </p>"""
    logging_filter: NotRequired[
        "capo_observabilityadmin.types.logging_filter.LoggingFilter"
    ]
    """<p> A filter configuration that determines which WAF log records to include or exclude. </p>"""
    log_type: NotRequired["capo_observabilityadmin.types.waf_log_type.WAFLogType"]
    """<p> The type of WAF logs to collect (currently supports WAF_LOGS). </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WAFLoggingParameters) -> dict:
    out: dict = {}
    if "redacted_fields" in value:
        import capo_observabilityadmin.types.redacted_fields

        out["RedactedFields"] = (
            capo_observabilityadmin.types.redacted_fields._serialize_json(
                value["redacted_fields"]
            )
        )
    if "logging_filter" in value:
        import capo_observabilityadmin.types.logging_filter

        out["LoggingFilter"] = (
            capo_observabilityadmin.types.logging_filter._serialize_json(
                value["logging_filter"]
            )
        )
    if "log_type" in value:
        import capo_observabilityadmin.types.waf_log_type

        out["LogType"] = capo_observabilityadmin.types.waf_log_type._serialize_json(
            value["log_type"]
        )
    return out


def _deserialize_json(data: dict) -> WAFLoggingParameters:
    out: WAFLoggingParameters = {}  # type: ignore[typeddict-item]
    if data.get("RedactedFields") is not None:
        import capo_observabilityadmin.types.redacted_fields

        out["redacted_fields"] = (
            capo_observabilityadmin.types.redacted_fields._deserialize_json(
                data["RedactedFields"]
            )
        )
    if data.get("LoggingFilter") is not None:
        import capo_observabilityadmin.types.logging_filter

        out["logging_filter"] = (
            capo_observabilityadmin.types.logging_filter._deserialize_json(
                data["LoggingFilter"]
            )
        )
    if data.get("LogType") is not None:
        import capo_observabilityadmin.types.waf_log_type

        out["log_type"] = capo_observabilityadmin.types.waf_log_type._deserialize_json(
            data["LogType"]
        )
    return out
