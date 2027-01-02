"""Generated from Smithy shape ``com.amazonaws.backup#RestoreJobCreator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn


class RestoreJobCreator(TypedDict, closed=True):
    restore_testing_plan_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a restore testing plan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RestoreJobCreator:
    out: RestoreJobCreator = {}  # type: ignore[typeddict-item]
    if data.get("RestoreTestingPlanArn") is not None:
        out["restore_testing_plan_arn"] = data["RestoreTestingPlanArn"]
    return out
