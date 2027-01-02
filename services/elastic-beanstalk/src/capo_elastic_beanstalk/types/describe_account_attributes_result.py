"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeAccountAttributesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.resource_quotas


class DescribeAccountAttributesResult(TypedDict, closed=True):
    resource_quotas: NotRequired[
        "capo_elastic_beanstalk.types.resource_quotas.ResourceQuotas"
    ]
    """<p>The Elastic Beanstalk resource quotas associated with the calling Amazon Web Services account.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeAccountAttributesResult:
    out: DescribeAccountAttributesResult = {}  # type: ignore[typeddict-item]
    child_resource_quotas = el.find("ResourceQuotas")
    if child_resource_quotas is not None:
        import capo_elastic_beanstalk.types.resource_quotas

        out["resource_quotas"] = (
            capo_elastic_beanstalk.types.resource_quotas._deserialize_query(
                child_resource_quotas
            )
        )
    return out
