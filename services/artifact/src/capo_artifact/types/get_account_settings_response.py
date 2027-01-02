"""Generated from Smithy shape ``com.amazonaws.artifact#GetAccountSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.account_settings


class GetAccountSettingsResponse(TypedDict, closed=True):
    account_settings: NotRequired[
        "capo_artifact.types.account_settings.AccountSettings"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccountSettingsResponse:
    out: GetAccountSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountSettings") is not None:
        import capo_artifact.types.account_settings

        out["account_settings"] = (
            capo_artifact.types.account_settings._deserialize_json(
                data["accountSettings"]
            )
        )
    return out
