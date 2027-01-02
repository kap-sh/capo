"""Generated from Smithy shape ``com.amazonaws.ec2#ImageReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_id
    import capo_ec2.types.image_reference_resource_type
    import capo_ec2.types.string


class ImageReference(TypedDict, closed=True):
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>The ID of the referenced image.</p>"""
    resource_type: NotRequired[
        "capo_ec2.types.image_reference_resource_type.ImageReferenceResourceType"
    ]
    """<p>The type of resource referencing the image.</p>"""
    arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource referencing the image.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImageReference:
    out: ImageReference = {}  # type: ignore[typeddict-item]
    child_image_id = el.find("imageId")
    if child_image_id is not None:
        out["image_id"] = str(child_image_id.text or "")
    child_resource_type = el.find("resourceType")
    if child_resource_type is not None:
        import capo_ec2.types.image_reference_resource_type

        out["resource_type"] = (
            capo_ec2.types.image_reference_resource_type._deserialize_ec2_query(
                child_resource_type
            )
        )
    child_arn = el.find("arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    return out
