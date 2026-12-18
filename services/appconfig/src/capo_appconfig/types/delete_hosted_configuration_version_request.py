"""Generated from Smithy shape ``com.amazonaws.appconfig#DeleteHostedConfigurationVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.integer
    import capo_appconfig.types.long_name
    import capo_appconfig.types.name


class DeleteHostedConfigurationVersionRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The application ID.</p>"""
    configuration_profile_id: "capo_appconfig.types.long_name.LongName"
    """<p>The configuration profile ID.</p>"""
    version_number: "capo_appconfig.types.integer.Integer"
    """<p>The versions number to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteHostedConfigurationVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteHostedConfigurationVersionRequest:
    out: DeleteHostedConfigurationVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("ConfigurationProfileId") is not None:
        out["configuration_profile_id"] = data["ConfigurationProfileId"]
    else:
        out["configuration_profile_id"] = ""
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    else:
        out["version_number"] = 0
    return out
