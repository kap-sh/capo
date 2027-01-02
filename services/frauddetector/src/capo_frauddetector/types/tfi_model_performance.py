"""Generated from Smithy shape ``com.amazonaws.frauddetector#TFIModelPerformance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.float
    import capo_frauddetector.types.uncertainty_range


class TFIModelPerformance(TypedDict, closed=True):
    auc: NotRequired["capo_frauddetector.types.float.float"]
    """<p> The area under the curve (auc). This summarizes the total positive rate (tpr) and false positive rate (FPR) across all possible model score thresholds. </p>"""
    uncertainty_range: NotRequired[
        "capo_frauddetector.types.uncertainty_range.UncertaintyRange"
    ]
    """<p> Indicates the range of area under curve (auc) expected from the TFI model. A range greater than 0.1 indicates higher model uncertainity. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TFIModelPerformance:
    out: TFIModelPerformance = {}  # type: ignore[typeddict-item]
    if data.get("auc") is not None:
        out["auc"] = float(data["auc"])
    if data.get("uncertaintyRange") is not None:
        import capo_frauddetector.types.uncertainty_range

        out["uncertainty_range"] = (
            capo_frauddetector.types.uncertainty_range._deserialize_aws_json_1_1(
                data["uncertaintyRange"]
            )
        )
    return out
