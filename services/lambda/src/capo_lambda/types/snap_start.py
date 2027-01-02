"""Generated from Smithy shape ``com.amazonaws.lambda#SnapStart``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.snap_start_apply_on


class SnapStart(TypedDict, closed=True):
    apply_on: NotRequired["capo_lambda.types.snap_start_apply_on.SnapStartApplyOn"]
    """<p>Set to <code>PublishedVersions</code> to create a snapshot of the initialized execution environment when you publish a function version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SnapStart) -> dict:
    out: dict = {}
    if "apply_on" in value:
        import capo_lambda.types.snap_start_apply_on

        out["ApplyOn"] = capo_lambda.types.snap_start_apply_on._serialize_json(
            value["apply_on"]
        )
    return out
