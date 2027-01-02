"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#GetTrustStoreRevocationContentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.location


class GetTrustStoreRevocationContentOutput(TypedDict, closed=True):
    location: NotRequired["capo_elastic_load_balancing_v2.types.location.Location"]
    """<p>The revocation files Amazon S3 URI.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetTrustStoreRevocationContentOutput:
    out: GetTrustStoreRevocationContentOutput = {}  # type: ignore[typeddict-item]
    child_location = el.find("Location")
    if child_location is not None:
        out["location"] = str(child_location.text or "")
    return out
