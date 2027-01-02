"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringAlertActions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_dashboard_indicator_action


class MonitoringAlertActions(TypedDict, closed=True):
    model_dashboard_indicator: NotRequired[
        "capo_sagemaker.types.model_dashboard_indicator_action.ModelDashboardIndicatorAction"
    ]
    """<p>An alert action taken to light up an icon on the Model Dashboard when an alert goes into <code>InAlert</code> status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringAlertActions:
    out: MonitoringAlertActions = {}  # type: ignore[typeddict-item]
    if data.get("ModelDashboardIndicator") is not None:
        import capo_sagemaker.types.model_dashboard_indicator_action

        out["model_dashboard_indicator"] = (
            capo_sagemaker.types.model_dashboard_indicator_action._deserialize_aws_json_1_1(
                data["ModelDashboardIndicator"]
            )
        )
    return out
