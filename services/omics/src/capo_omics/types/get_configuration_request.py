"""Generated from Smithy shape ``com.amazonaws.omics#GetConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.configuration_name


class GetConfigurationRequest(TypedDict, closed=True):
    name: "capo_omics.types.configuration_name.ConfigurationName"
    """<p>Configuration name to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfigurationRequest) -> dict:
    out: dict = {}
    return out
