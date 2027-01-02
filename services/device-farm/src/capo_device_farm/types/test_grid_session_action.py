"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridSessionAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.date_time
    import capo_device_farm.types.long
    import capo_device_farm.types.string


class TestGridSessionAction(TypedDict, closed=True):
    action: NotRequired["capo_device_farm.types.string.String"]
    """<p>The action taken by the session.</p>"""
    started: NotRequired["capo_device_farm.types.date_time.DateTime"]
    """<p>The time that the session invoked the action.</p>"""
    duration: NotRequired["capo_device_farm.types.long.Long"]
    """<p>The time, in milliseconds, that the action took to complete in the browser.</p>"""
    status_code: NotRequired["capo_device_farm.types.string.String"]
    """<p>HTTP status code returned to the browser when the action was taken.</p>"""
    request_method: NotRequired["capo_device_farm.types.string.String"]
    """<p>HTTP method that the browser used to make the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TestGridSessionAction:
    out: TestGridSessionAction = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        out["action"] = data["action"]
    if data.get("started") is not None:
        import capo_device_farm.types.date_time

        out["started"] = capo_device_farm.types.date_time._deserialize_aws_json_1_1(
            data["started"]
        )
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    if data.get("statusCode") is not None:
        out["status_code"] = data["statusCode"]
    if data.get("requestMethod") is not None:
        out["request_method"] = data["requestMethod"]
    return out
