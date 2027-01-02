"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentStopCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.stop_condition_source
    import capo_fis.types.stop_condition_value


class ExperimentStopCondition(TypedDict, closed=True):
    source: NotRequired["capo_fis.types.stop_condition_source.StopConditionSource"]
    """<p>The source for the stop condition.</p>"""
    value: NotRequired["capo_fis.types.stop_condition_value.StopConditionValue"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch alarm, if applicable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentStopCondition:
    out: ExperimentStopCondition = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
