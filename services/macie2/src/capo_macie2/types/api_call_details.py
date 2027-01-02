"""Generated from Smithy shape ``com.amazonaws.macie2#ApiCallDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601


class ApiCallDetails(TypedDict, closed=True):
    api: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the operation that was invoked most recently and produced the finding.</p>"""
    api_service_name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The URL of the Amazon Web Services service that provides the operation, for example: s3.amazonaws.com.</p>"""
    first_seen: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The first date and time, in UTC and extended ISO 8601 format, when any operation was invoked and produced the finding.</p>"""
    last_seen: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The most recent date and time, in UTC and extended ISO 8601 format, when the specified operation (api) was invoked and produced the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiCallDetails:
    out: ApiCallDetails = {}  # type: ignore[typeddict-item]
    if data.get("api") is not None:
        out["api"] = data["api"]
    if data.get("apiServiceName") is not None:
        out["api_service_name"] = data["apiServiceName"]
    if data.get("firstSeen") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["first_seen"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["firstSeen"]
        )
    if data.get("lastSeen") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["last_seen"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["lastSeen"]
        )
    return out
