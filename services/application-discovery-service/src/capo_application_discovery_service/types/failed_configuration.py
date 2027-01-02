"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#FailedConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration_id
    import capo_application_discovery_service.types.error_message
    import capo_application_discovery_service.types.error_status_code


class FailedConfiguration(TypedDict, closed=True):
    configuration_id: NotRequired[
        "capo_application_discovery_service.types.configuration_id.ConfigurationId"
    ]
    """<p> The unique identifier of the configuration the failed to delete. </p>"""
    error_status_code: (
        "capo_application_discovery_service.types.error_status_code.ErrorStatusCode"
    )
    """<p> The integer error code associated with the error message. </p>"""
    error_message: NotRequired[
        "capo_application_discovery_service.types.error_message.ErrorMessage"
    ]
    """<p> A descriptive message indicating why the associated configuration failed to delete. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FailedConfiguration:
    out: FailedConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    if data.get("errorStatusCode") is not None:
        out["error_status_code"] = data["errorStatusCode"]
    else:
        out["error_status_code"] = 0
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
