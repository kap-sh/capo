"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TrustStoreAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.trust_store_association_resource_arn


class TrustStoreAssociation(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_association_resource_arn.TrustStoreAssociationResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TrustStoreAssociation:
    out: TrustStoreAssociation = {}  # type: ignore[typeddict-item]
    child_resource_arn = el.find("ResourceArn")
    if child_resource_arn is not None:
        out["resource_arn"] = str(child_resource_arn.text or "")
    return out
