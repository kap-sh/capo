"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#LaunchTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.resource_id


class LaunchTemplate(TypedDict, closed=True):
    id: NotRequired["capo_elastic_beanstalk.types.resource_id.ResourceId"]
    """<p>The ID of the launch template.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LaunchTemplate:
    out: LaunchTemplate = {}  # type: ignore[typeddict-item]
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    return out
