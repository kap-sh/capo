"""Generated from Smithy shape ``com.amazonaws.backup#DeleteRestoreTestingPlanInput``."""

from typing_extensions import TypedDict


class DeleteRestoreTestingPlanInput(TypedDict, closed=True):
    restore_testing_plan_name: "str"
    """<p>Required unique name of the restore testing plan you wish to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRestoreTestingPlanInput) -> dict:
    out: dict = {}
    return out
