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
def serialize_json(value: RestoreBranchRequest) -> dict:
    out: dict = {}
    out["BranchArn"] = value["branch_arn"]
    import capo_amplifygen3.types._prelude.timestamp

    out["RestoreToTime"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["restore_to_time"]
    )
    return out


def deserialize_json(data: dict) -> RestoreBranchRequest:
    out: RestoreBranchRequest = {}  # type: ignore[typeddict-item]
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    if data.get("RestoreToTime") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["restore_to_time"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["RestoreToTime"]
            )
        )
    else:
        import datetime

        out["restore_to_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
