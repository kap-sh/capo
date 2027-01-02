"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelDashboardIndicatorAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean


class ModelDashboardIndicatorAction(TypedDict, closed=True):
    enabled: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Indicates whether the alert action is turned on.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelDashboardIndicatorAction:
    out: ModelDashboardIndicatorAction = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
