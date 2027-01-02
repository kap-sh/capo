"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#UpdateApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.application_description
    import capo_application_discovery_service.types.application_id
    import capo_application_discovery_service.types.application_name
    import capo_application_discovery_service.types.application_wave


class UpdateApplicationRequest(TypedDict, closed=True):
    configuration_id: (
        "capo_application_discovery_service.types.application_id.ApplicationId"
    )
    """<p>Configuration ID of the application to be updated.</p>"""
    name: NotRequired[
        "capo_application_discovery_service.types.application_name.ApplicationName"
    ]
    """<p>New name of the application to be updated.</p>"""
    description: NotRequired[
        "capo_application_discovery_service.types.application_description.ApplicationDescription"
    ]
    """<p>New description of the application to be updated.</p>"""
    wave: NotRequired[
        "capo_application_discovery_service.types.application_wave.ApplicationWave"
    ]
    """<p>The new migration wave of the application that you want to update.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateApplicationRequest) -> dict:
    out: dict = {}
    out["configurationId"] = value["configuration_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "wave" in value:
        out["wave"] = value["wave"]
    return out
