"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.container_image_details


class ResourceDetails(TypedDict, closed=True):
    container_image: NotRequired[
        "capo_ecr_public.types.container_image_details.ContainerImageDetails"
    ]
    """<p>An object that contains details about the container image involved in the finding.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ResourceDetails) -> dict:
    out: dict = {}
    if "container_image" in value:
        import capo_ecr_public.types.container_image_details

        out["containerImage"] = (
            capo_ecr_public.types.container_image_details.serialize_aws_json_1_1(
                value["container_image"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ResourceDetails:
    out: ResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("containerImage") is not None:
        import capo_ecr_public.types.container_image_details

        out["container_image"] = (
            capo_ecr_public.types.container_image_details.deserialize_aws_json_1_1(
                data["containerImage"]
            )
        )
    return out
