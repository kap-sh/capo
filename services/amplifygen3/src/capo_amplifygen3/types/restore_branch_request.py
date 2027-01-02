"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RestoreBranchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.branch_arn


class RestoreBranchRequest(TypedDict, closed=True):
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored.</p>"""
    restore_to_time: "datetime.datetime"
    """<p>The point in time to restore the production branch to. The time must be within the window that GetRestoreWindow returns and can't be in the future. Fractions of a second are ignored.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RestoreBranchRequest) -> dict:
    out: dict = {}
    out["BranchArn"] = value["branch_arn"]
    import capo_amplifygen3.types._prelude.timestamp

    out["RestoreToTime"] = capo_amplifygen3.types._prelude.timestamp._serialize_json(
        value["restore_to_time"]
    )
    return out
