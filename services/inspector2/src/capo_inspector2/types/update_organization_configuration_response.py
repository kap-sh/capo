"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateOrganizationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_inspector2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_inspector2.types.auto_enable


class UpdateOrganizationConfigurationResponse(TypedDict, closed=True):
    auto_enable: "capo_inspector2.types.auto_enable.AutoEnable"
    """<p>The updated status of scan types automatically enabled for new members of your Amazon Inspector organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateOrganizationConfigurationResponse:
    out: UpdateOrganizationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("autoEnable") is not None:
        import capo_inspector2.types.auto_enable

        out["auto_enable"] = capo_inspector2.types.auto_enable._deserialize_json(
            data["autoEnable"]
        )
    else:
        raise DeserializationError(
            "UpdateOrganizationConfigurationResponse.auto_enable required"
        )
    return out
