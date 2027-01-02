"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeployedImage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.container_image
    import capo_sagemaker.types.timestamp


class DeployedImage(TypedDict, closed=True):
    specified_image: NotRequired["capo_sagemaker.types.container_image.ContainerImage"]
    """<p>The image path you specified when you created the model.</p>"""
    resolved_image: NotRequired["capo_sagemaker.types.container_image.ContainerImage"]
    """<p>The specific digest path of the image hosted in this <code>ProductionVariant</code>.</p>"""
    resolution_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time when the image path for the model resolved to the <code>ResolvedImage</code> </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeployedImage:
    out: DeployedImage = {}  # type: ignore[typeddict-item]
    if data.get("SpecifiedImage") is not None:
        out["specified_image"] = data["SpecifiedImage"]
    if data.get("ResolvedImage") is not None:
        out["resolved_image"] = data["ResolvedImage"]
    if data.get("ResolutionTime") is not None:
        import capo_sagemaker.types.timestamp

        out["resolution_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["ResolutionTime"]
            )
        )
    return out
