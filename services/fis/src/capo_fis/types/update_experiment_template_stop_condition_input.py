"""Generated from Smithy shape ``com.amazonaws.fis#UpdateExperimentTemplateStopConditionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.stop_condition_source
    import capo_fis.types.stop_condition_value


class UpdateExperimentTemplateStopConditionInput(TypedDict, closed=True):
    source: "capo_fis.types.stop_condition_source.StopConditionSource"
    """<p>The source for the stop condition. Specify <code>aws:cloudwatch:alarm</code> if the stop condition is defined by a CloudWatch alarm. Specify <code>none</code> if there is no stop condition.</p>"""
    value: NotRequired["capo_fis.types.stop_condition_value.StopConditionValue"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch alarm.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateExperimentTemplateStopConditionInput) -> dict:
    out: dict = {}
    out["source"] = value["source"]
    if "value" in value:
        out["value"] = value["value"]
    return out
