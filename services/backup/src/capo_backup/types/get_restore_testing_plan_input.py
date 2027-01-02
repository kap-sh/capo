"""Generated from Smithy shape ``com.amazonaws.backup#GetRestoreTestingPlanInput``."""

from typing_extensions import TypedDict


class GetRestoreTestingPlanInput(TypedDict, closed=True):
    restore_testing_plan_name: "str"
    """<p>Required unique name of the restore testing plan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRestoreTestingPlanInput) -> dict:
    out: dict = {}
    return out
