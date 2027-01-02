"""Generated from Smithy shape ``com.amazonaws.route53#CollectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.arn
    import capo_route_53.types.collection_name
    import capo_route_53.types.collection_version
    import capo_route_53.types.uuid


class CollectionSummary(TypedDict, closed=True):
    arn: NotRequired["capo_route_53.types.arn.ARN"]
    """<p>The ARN of the collection summary. Can be used to reference the collection in IAM policy or cross-account.</p>"""
    id: NotRequired["capo_route_53.types.uuid.UUID"]
    """<p>Unique ID for the CIDR collection.</p>"""
    name: NotRequired["capo_route_53.types.collection_name.CollectionName"]
    """<p>The name of a CIDR collection.</p>"""
    version: NotRequired["capo_route_53.types.collection_version.CollectionVersion"]
    """<p>A sequential counter that Route 53 sets to 1 when you create a CIDR collection and increments by 1 each time you update settings for the CIDR collection.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CollectionSummary:
    out: CollectionSummary = {}  # type: ignore[typeddict-item]
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    child_version = el.find("Version")
    if child_version is not None:
        out["version"] = int(child_version.text or "")
    return out
