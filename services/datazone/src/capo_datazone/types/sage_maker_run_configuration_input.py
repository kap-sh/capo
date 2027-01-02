"""Generated from Smithy shape ``com.amazonaws.datazone#SageMakerRunConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.tracking_assets


class SageMakerRunConfigurationInput(TypedDict, closed=True):
    tracking_assets: "capo_datazone.types.tracking_assets.TrackingAssets"
    """<p>The tracking assets of the Amazon SageMaker run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SageMakerRunConfigurationInput) -> dict:
    out: dict = {}
    import capo_datazone.types.tracking_assets

    out["trackingAssets"] = capo_datazone.types.tracking_assets._serialize_json(
        value["tracking_assets"]
    )
    return out
