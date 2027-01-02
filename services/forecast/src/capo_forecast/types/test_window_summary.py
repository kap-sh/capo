"""Generated from Smithy shape ``com.amazonaws.forecast#TestWindowSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.error_message
    import capo_forecast.types.status
    import capo_forecast.types.timestamp


class TestWindowSummary(TypedDict, closed=True):
    test_window_start: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The time at which the test began.</p>"""
    test_window_end: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The time at which the test ended.</p>"""
    status: NotRequired["capo_forecast.types.status.Status"]
    """<p>The status of the test. Possible status values are:</p> <ul> <li> <p> <code>ACTIVE</code> </p> </li> <li> <p> <code>CREATE_IN_PROGRESS</code> </p> </li> <li> <p> <code>CREATE_FAILED</code> </p> </li> </ul>"""
    message: NotRequired["capo_forecast.types.error_message.ErrorMessage"]
    """<p>If the test failed, the reason why it failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TestWindowSummary:
    out: TestWindowSummary = {}  # type: ignore[typeddict-item]
    if data.get("TestWindowStart") is not None:
        import capo_forecast.types.timestamp

        out["test_window_start"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["TestWindowStart"]
            )
        )
    if data.get("TestWindowEnd") is not None:
        import capo_forecast.types.timestamp

        out["test_window_end"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["TestWindowEnd"]
            )
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
