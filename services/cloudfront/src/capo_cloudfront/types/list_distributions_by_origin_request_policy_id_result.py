"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionsByOriginRequestPolicyIdResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_id_list


class ListDistributionsByOriginRequestPolicyIdResult(TypedDict, closed=True):
    distribution_id_list: NotRequired[
        "capo_cloudfront.types.distribution_id_list.DistributionIdList"
    ]
    """<p>A list of distribution IDs.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListDistributionsByOriginRequestPolicyIdResult:
    out: ListDistributionsByOriginRequestPolicyIdResult = {}  # type: ignore[typeddict-item]
    child_distribution_id_list = el.find("DistributionIdList")
    if child_distribution_id_list is not None:
        import capo_cloudfront.types.distribution_id_list

        out["distribution_id_list"] = (
            capo_cloudfront.types.distribution_id_list._deserialize_xml(
                child_distribution_id_list
            )
        )
    return out
