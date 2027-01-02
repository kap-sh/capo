"""Generated from Smithy shape ``com.amazonaws.proton#UpdateAccountSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.account_settings


class UpdateAccountSettingsOutput(TypedDict, closed=True):
    account_settings: "capo_proton.types.account_settings.AccountSettings"
    """<p>The Proton pipeline service role and repository data shared across the Amazon Web Services account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateAccountSettingsOutput:
    out: UpdateAccountSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("accountSettings") is not None:
        import capo_proton.types.account_settings

        out["account_settings"] = (
            capo_proton.types.account_settings._deserialize_aws_json_1_0(
                data["accountSettings"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAccountSettingsOutput.account_settings required"
        )
    return out
