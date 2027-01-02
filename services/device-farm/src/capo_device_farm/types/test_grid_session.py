"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridSession``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.date_time
    import capo_device_farm.types.device_farm_arn
    import capo_device_farm.types.double
    import capo_device_farm.types.string
    import capo_device_farm.types.test_grid_session_status


class TestGridSession(TypedDict, closed=True):
    arn: NotRequired["capo_device_farm.types.device_farm_arn.DeviceFarmArn"]
    """<p>The ARN of the session.</p>"""
    status: NotRequired[
        "capo_device_farm.types.test_grid_session_status.TestGridSessionStatus"
    ]
    """<p>The state of the session.</p>"""
    created: NotRequired["capo_device_farm.types.date_time.DateTime"]
    """<p>The time that the session was started.</p>"""
    ended: NotRequired["capo_device_farm.types.date_time.DateTime"]
    """<p>The time the session ended.</p>"""
    billing_minutes: NotRequired["capo_device_farm.types.double.Double"]
    """<p>The number of billed minutes that were used for this session. </p>"""
    selenium_properties: NotRequired["capo_device_farm.types.string.String"]
    """<p>A JSON object of options and parameters passed to the Selenium WebDriver.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TestGridSession:
    out: TestGridSession = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        import capo_device_farm.types.test_grid_session_status

        out["status"] = (
            capo_device_farm.types.test_grid_session_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("created") is not None:
        import capo_device_farm.types.date_time

        out["created"] = capo_device_farm.types.date_time._deserialize_aws_json_1_1(
            data["created"]
        )
    if data.get("ended") is not None:
        import capo_device_farm.types.date_time

        out["ended"] = capo_device_farm.types.date_time._deserialize_aws_json_1_1(
            data["ended"]
        )
    if data.get("billingMinutes") is not None:
        out["billing_minutes"] = float(data["billingMinutes"])
    if data.get("seleniumProperties") is not None:
        out["selenium_properties"] = data["seleniumProperties"]
    return out
