"""Generated from Smithy shape ``com.amazonaws.devicefarm#CreateTestGridUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_farm_arn
    import capo_device_farm.types.test_grid_url_expires_in_seconds_input


class CreateTestGridUrlRequest(TypedDict, closed=True):
    project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn"
    """<p>ARN (from <a>CreateTestGridProject</a> or <a>ListTestGridProjects</a>) to associate with the short-term URL. </p>"""
    expires_in_seconds: "capo_device_farm.types.test_grid_url_expires_in_seconds_input.TestGridUrlExpiresInSecondsInput"
    """<p>Lifetime, in seconds, of the URL.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTestGridUrlRequest) -> dict:
    out: dict = {}
    out["projectArn"] = value["project_arn"]
    out["expiresInSeconds"] = value["expires_in_seconds"]
    return out
