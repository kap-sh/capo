"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanConfigurationRecoveryPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.non_empty_string
    import capo_guardduty.types.scan_configuration_continuous_scan_details


class ScanConfigurationRecoveryPoint(TypedDict, closed=True):
    backup_vault_name: NotRequired[
        "capo_guardduty.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the Amazon Web Services Backup vault that contains the recovery point for the scanned.</p>"""
    continuous_scan_details: NotRequired[
        "capo_guardduty.types.scan_configuration_continuous_scan_details.ScanConfigurationContinuousScanDetails"
    ]
    """<p>The time range within the continuous backup in Amazon Web Services Backup that was scanned for a point-in-time recovery resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanConfigurationRecoveryPoint:
    out: ScanConfigurationRecoveryPoint = {}  # type: ignore[typeddict-item]
    if data.get("backupVaultName") is not None:
        out["backup_vault_name"] = data["backupVaultName"]
    if data.get("continuousScanDetails") is not None:
        import capo_guardduty.types.scan_configuration_continuous_scan_details

        out["continuous_scan_details"] = (
            capo_guardduty.types.scan_configuration_continuous_scan_details._deserialize_json(
                data["continuousScanDetails"]
            )
        )
    return out
