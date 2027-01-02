"""Generated from Smithy shape ``com.amazonaws.appconfig#GetHostedConfigurationVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.integer
    import capo_appconfig.types.long_name
    import capo_appconfig.types.name


class GetHostedConfigurationVersionRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The application ID.</p>"""
    configuration_profile_id: "capo_appconfig.types.long_name.LongName"
    """<p>The configuration profile ID.</p>"""
    version_number: "capo_appconfig.types.integer.Integer"
    """<p>The version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetHostedConfigurationVersionRequest) -> dict:
    out: dict = {}
    return out
