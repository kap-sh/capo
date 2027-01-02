"""Generated from Smithy shape ``com.amazonaws.frauddetector#TrainingMetricsV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.ati_training_metrics_value
    import capo_frauddetector.types.ofi_training_metrics_value
    import capo_frauddetector.types.tfi_training_metrics_value


class TrainingMetricsV2(TypedDict, closed=True):
    ofi: NotRequired[
        "capo_frauddetector.types.ofi_training_metrics_value.OFITrainingMetricsValue"
    ]
    """<p> The Online Fraud Insights (OFI) model training metric details. </p>"""
    tfi: NotRequired[
        "capo_frauddetector.types.tfi_training_metrics_value.TFITrainingMetricsValue"
    ]
    """<p> The Transaction Fraud Insights (TFI) model training metric details. </p>"""
    ati: NotRequired[
        "capo_frauddetector.types.ati_training_metrics_value.ATITrainingMetricsValue"
    ]
    """<p> The Account Takeover Insights (ATI) model training metric details. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingMetricsV2:
    out: TrainingMetricsV2 = {}  # type: ignore[typeddict-item]
    if data.get("ofi") is not None:
        import capo_frauddetector.types.ofi_training_metrics_value

        out["ofi"] = (
            capo_frauddetector.types.ofi_training_metrics_value._deserialize_aws_json_1_1(
                data["ofi"]
            )
        )
    if data.get("tfi") is not None:
        import capo_frauddetector.types.tfi_training_metrics_value

        out["tfi"] = (
            capo_frauddetector.types.tfi_training_metrics_value._deserialize_aws_json_1_1(
                data["tfi"]
            )
        )
    if data.get("ati") is not None:
        import capo_frauddetector.types.ati_training_metrics_value

        out["ati"] = (
            capo_frauddetector.types.ati_training_metrics_value._deserialize_aws_json_1_1(
                data["ati"]
            )
        )
    return out
