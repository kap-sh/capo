"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionsByOwnedResourceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_id_owner_list


class ListDistributionsByOwnedResourceResult(TypedDict, closed=True):
    distribution_list: NotRequired[
        "capo_cloudfront.types.distribution_id_owner_list.DistributionIdOwnerList"
    ]
    """<p>The list of distributions that are using the shared resource.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListDistributionsByOwnedResourceResult:
    out: ListDistributionsByOwnedResourceResult = {}  # type: ignore[typeddict-item]
    child_distribution_list = el.find("DistributionList")
    if child_distribution_list is not None:
        import capo_cloudfront.types.distribution_id_owner_list

        out["distribution_list"] = (
            capo_cloudfront.types.distribution_id_owner_list._deserialize_xml(
                child_distribution_list
            )
        )
    return out
