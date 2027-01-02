"""Generated from Smithy shape ``com.amazonaws.ssmsap#BackintConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.backint_mode


class BackintConfig(TypedDict, closed=True):
    backint_mode: "capo_ssm_sap.types.backint_mode.BackintMode"
    """<p>AWS service for your database backup.</p>"""
    ensure_no_backup_in_process: "bool"
    """<p/>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BackintConfig) -> dict:
    out: dict = {}
    import capo_ssm_sap.types.backint_mode

    out["BackintMode"] = capo_ssm_sap.types.backint_mode._serialize_json(
        value["backint_mode"]
    )
    out["EnsureNoBackupInProcess"] = value["ensure_no_backup_in_process"]
    return out
