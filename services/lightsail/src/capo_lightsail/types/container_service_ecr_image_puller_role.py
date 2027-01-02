"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServiceECRImagePullerRole``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.string


class ContainerServiceECRImagePullerRole(TypedDict, closed=True):
    is_active: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value that indicates whether the role is activated.</p>"""
    principal_arn: NotRequired["capo_lightsail.types.string.string"]
    """<p>The Amazon Resource Name (ARN) of the role, if it is activated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContainerServiceECRImagePullerRole:
    out: ContainerServiceECRImagePullerRole = {}  # type: ignore[typeddict-item]
    if data.get("isActive") is not None:
        out["is_active"] = data["isActive"]
    if data.get("principalArn") is not None:
        out["principal_arn"] = data["principalArn"]
    return out
