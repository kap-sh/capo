"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RestoreSourceBranch``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.branch_name


class RestoreSourceBranch(TypedDict, closed=True):
    branch_name: "capo_amplifygen3.types.branch_name.BranchName"
    """<p>The name of the branch that the data was restored from.</p>"""
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch that the data was restored from.</p>"""
    restore_to_time: "datetime.datetime"
    """<p>The point in time that the data was restored to.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RestoreSourceBranch) -> dict:
    out: dict = {}
    out["BranchName"] = value["branch_name"]
    out["BranchArn"] = value["branch_arn"]
    import capo_amplifygen3.types._prelude.timestamp

    out["RestoreToTime"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["restore_to_time"]
    )
    return out


def deserialize_json(data: dict) -> RestoreSourceBranch:
    out: RestoreSourceBranch = {}  # type: ignore[typeddict-item]
    if data.get("BranchName") is not None:
        out["branch_name"] = data["BranchName"]
    else:
        out["branch_name"] = ""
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
