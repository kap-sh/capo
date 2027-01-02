"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#CreateApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.string


class CreateApplicationResponse(TypedDict, closed=True):
    configuration_id: NotRequired[
        "capo_application_discovery_service.types.string.String"
    ]
    """<p>The configuration ID of an application to be created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateApplicationResponse:
    out: CreateApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurationId") is not None:
        out["configuration_id"] = data["configurationId"]
    return out
