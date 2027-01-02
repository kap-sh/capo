"""Generated from Smithy shape ``com.amazonaws.resiliencehub#Experiment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.string255


class Experiment(TypedDict, closed=True):
    experiment_arn: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Amazon Resource Name (ARN) of the FIS experiment.</p>"""
    experiment_template_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Identifier of the FIS experiment template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Experiment:
    out: Experiment = {}  # type: ignore[typeddict-item]
    if data.get("experimentArn") is not None:
        out["experiment_arn"] = data["experimentArn"]
    if data.get("experimentTemplateId") is not None:
        out["experiment_template_id"] = data["experimentTemplateId"]
    return out
