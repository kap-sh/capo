"""Generated from Smithy shape ``com.amazonaws.lightsail#RegisterContainerImageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_image


class RegisterContainerImageResult(TypedDict, closed=True):
    container_image: NotRequired["capo_lightsail.types.container_image.ContainerImage"]
    """<p>An object that describes a container image that is registered to a Lightsail container service</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterContainerImageResult:
    out: RegisterContainerImageResult = {}  # type: ignore[typeddict-item]
    if data.get("containerImage") is not None:
        import capo_lightsail.types.container_image

        out["container_image"] = (
            capo_lightsail.types.container_image._deserialize_aws_json_1_1(
                data["containerImage"]
            )
        )
    return out
