"""Generated from Smithy shape ``com.amazonaws.lightsail#GetContainerImagesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_image_list


class GetContainerImagesResult(TypedDict, closed=True):
    container_images: NotRequired[
        "capo_lightsail.types.container_image_list.ContainerImageList"
    ]
    """<p>An array of objects that describe container images that are registered to the container service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContainerImagesResult:
    out: GetContainerImagesResult = {}  # type: ignore[typeddict-item]
    if data.get("containerImages") is not None:
        import capo_lightsail.types.container_image_list

        out["container_images"] = (
            capo_lightsail.types.container_image_list._deserialize_aws_json_1_1(
                data["containerImages"]
            )
        )
    return out
