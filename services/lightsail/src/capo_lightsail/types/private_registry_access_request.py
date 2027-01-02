"""Generated from Smithy shape ``com.amazonaws.lightsail#PrivateRegistryAccessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_ecr_image_puller_role_request


class PrivateRegistryAccessRequest(TypedDict, closed=True):
    ecr_image_puller_role: NotRequired[
        "capo_lightsail.types.container_service_ecr_image_puller_role_request.ContainerServiceECRImagePullerRoleRequest"
    ]
    """<p>An object to describe a request to activate or deactivate the role that you can use to grant an Amazon Lightsail container service access to Amazon Elastic Container Registry (Amazon ECR) private repositories.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrivateRegistryAccessRequest) -> dict:
    out: dict = {}
    if "ecr_image_puller_role" in value:
        import capo_lightsail.types.container_service_ecr_image_puller_role_request

        out["ecrImagePullerRole"] = (
            capo_lightsail.types.container_service_ecr_image_puller_role_request._serialize_aws_json_1_1(
                value["ecr_image_puller_role"]
            )
        )
    return out
