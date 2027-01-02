"""Generated from Smithy shape ``com.amazonaws.guardduty#RecoveryPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.continuous_scan_details
    import capo_guardduty.types.string


class RecoveryPoint(TypedDict, closed=True):
    backup_vault_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the Amazon Web Services Backup vault that contains the name of the recovery point to be scanned.</p>"""
    continuous_scan_details: NotRequired[
        "capo_guardduty.types.continuous_scan_details.ContinuousScanDetails"
    ]
    """<p>Contains information about the time range within the continuous backup in Amazon Web Services Backup to scan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecoveryPoint) -> dict:
    out: dict = {}
    if "backup_vault_name" in value:
        out["backupVaultName"] = value["backup_vault_name"]
    if "continuous_scan_details" in value:
        import capo_guardduty.types.continuous_scan_details

        out["continuousScanDetails"] = (
            capo_guardduty.types.continuous_scan_details._serialize_json(
                value["continuous_scan_details"]
            )
        )
    return out
