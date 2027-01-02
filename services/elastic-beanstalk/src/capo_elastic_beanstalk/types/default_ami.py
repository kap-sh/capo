"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DefaultAmi``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.ami_architecture
    import capo_elastic_beanstalk.types.image_id


class DefaultAmi(TypedDict, closed=True):
    architecture: NotRequired[
        "capo_elastic_beanstalk.types.ami_architecture.AmiArchitecture"
    ]
    """<p>The processor architecture of the AMI.</p>"""
    image_id: NotRequired["capo_elastic_beanstalk.types.image_id.ImageId"]
    """<p>The ID of the AMI.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DefaultAmi:
    out: DefaultAmi = {}  # type: ignore[typeddict-item]
    child_architecture = el.find("Architecture")
    if child_architecture is not None:
        import capo_elastic_beanstalk.types.ami_architecture

        out["architecture"] = (
            capo_elastic_beanstalk.types.ami_architecture._deserialize_query(
                child_architecture
            )
        )
    child_image_id = el.find("ImageId")
    if child_image_id is not None:
        out["image_id"] = str(child_image_id.text or "")
    return out
