"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ObjectiveResourceFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controlcatalog.types.objective_arn


class ObjectiveResourceFilter(TypedDict, closed=True):
    arn: NotRequired["capo_controlcatalog.types.objective_arn.ObjectiveArn"]
    """<p>The Amazon Resource Name (ARN) of the objective.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectiveResourceFilter) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    return out
