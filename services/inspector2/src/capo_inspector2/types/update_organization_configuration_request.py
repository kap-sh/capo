"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateOrganizationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.auto_enable


class UpdateOrganizationConfigurationRequest(TypedDict, closed=True):
    auto_enable: "capo_inspector2.types.auto_enable.AutoEnable"
    """<p>Defines which scan types are enabled automatically for new members of your Amazon Inspector organization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateOrganizationConfigurationRequest) -> dict:
    out: dict = {}
    import capo_inspector2.types.auto_enable

    out["autoEnable"] = capo_inspector2.types.auto_enable._serialize_json(
        value["auto_enable"]
    )
    return out
