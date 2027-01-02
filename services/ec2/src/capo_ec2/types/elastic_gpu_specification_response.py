"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpuSpecificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class ElasticGpuSpecificationResponse(TypedDict, closed=True):
    type: NotRequired["capo_ec2.types.string.String"]
    """<p>Deprecated.</p> <note> <p>Amazon Elastic Graphics reached end of life on January 8, 2024.</p> </note>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ElasticGpuSpecificationResponse:
    out: ElasticGpuSpecificationResponse = {}  # type: ignore[typeddict-item]
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = str(child_type.text or "")
    return out
