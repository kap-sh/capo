"""Generated from Smithy shape ``com.amazonaws.glacier#GetVaultNotificationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.vault_notification_config


class GetVaultNotificationsOutput(TypedDict, closed=True):
    vault_notification_config: NotRequired[
        "capo_glacier.types.vault_notification_config.VaultNotificationConfig"
    ]
    """<p>Returns the notification configuration set on the vault.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVaultNotificationsOutput:
    out: GetVaultNotificationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("vaultNotificationConfig") is not None:
        import capo_glacier.types.vault_notification_config

        out["vault_notification_config"] = (
            capo_glacier.types.vault_notification_config._deserialize_json(
                data["vaultNotificationConfig"]
            )
        )
    return out
