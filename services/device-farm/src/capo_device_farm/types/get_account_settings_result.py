"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetAccountSettingsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.account_settings


class GetAccountSettingsResult(TypedDict, closed=True):
    account_settings: NotRequired[
        "capo_device_farm.types.account_settings.AccountSettings"
    ]
    """<p>The account settings.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAccountSettingsResult:
    out: GetAccountSettingsResult = {}  # type: ignore[typeddict-item]
    if data.get("accountSettings") is not None:
        import capo_device_farm.types.account_settings

        out["account_settings"] = (
            capo_device_farm.types.account_settings._deserialize_aws_json_1_1(
                data["accountSettings"]
            )
        )
    return out
