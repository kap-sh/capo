"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UpdateAccountSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.account_settings


class UpdateAccountSettingsOutput(TypedDict, closed=True):
    account_settings: NotRequired[
        "capo_resource_groups.types.account_settings.AccountSettings"
    ]
    """<p>A structure that displays the status of the optional features in the account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAccountSettingsOutput:
    out: UpdateAccountSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("AccountSettings") is not None:
        import capo_resource_groups.types.account_settings

        out["account_settings"] = (
            capo_resource_groups.types.account_settings._deserialize_json(
                data["AccountSettings"]
            )
        )
    return out
