"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#DeleteConfigurationManagerInput``."""

from typing_extensions import TypedDict


class DeleteConfigurationManagerInput(TypedDict, closed=True):
    manager_arn: "str"
    """<p>The ID of the configuration manager.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConfigurationManagerInput) -> dict:
    out: dict = {}
    return out
