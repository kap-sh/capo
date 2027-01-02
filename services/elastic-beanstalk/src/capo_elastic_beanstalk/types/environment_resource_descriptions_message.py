"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentResourceDescriptionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_resource_description


class EnvironmentResourceDescriptionsMessage(TypedDict, closed=True):
    environment_resources: NotRequired[
        "capo_elastic_beanstalk.types.environment_resource_description.EnvironmentResourceDescription"
    ]
    """<p> A list of <a>EnvironmentResourceDescription</a>. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EnvironmentResourceDescriptionsMessage:
    out: EnvironmentResourceDescriptionsMessage = {}  # type: ignore[typeddict-item]
    child_environment_resources = el.find("EnvironmentResources")
    if child_environment_resources is not None:
        import capo_elastic_beanstalk.types.environment_resource_description

        out["environment_resources"] = (
            capo_elastic_beanstalk.types.environment_resource_description._deserialize_query(
                child_environment_resources
            )
        )
    return out
