"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ResourceQuota``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.boxed_int


class ResourceQuota(TypedDict, closed=True):
    maximum: NotRequired["capo_elastic_beanstalk.types.boxed_int.BoxedInt"]
    """<p>The maximum number of instances of this Elastic Beanstalk resource type that an Amazon Web Services account can use.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceQuota:
    out: ResourceQuota = {}  # type: ignore[typeddict-item]
    child_maximum = el.find("Maximum")
    if child_maximum is not None:
        out["maximum"] = int(child_maximum.text or "")
    return out
