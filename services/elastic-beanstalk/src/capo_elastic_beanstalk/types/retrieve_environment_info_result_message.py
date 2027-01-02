"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#RetrieveEnvironmentInfoResultMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_info_description_list


class RetrieveEnvironmentInfoResultMessage(TypedDict, closed=True):
    environment_info: NotRequired[
        "capo_elastic_beanstalk.types.environment_info_description_list.EnvironmentInfoDescriptionList"
    ]
    """<p> The <a>EnvironmentInfoDescription</a> of the environment. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RetrieveEnvironmentInfoResultMessage:
    out: RetrieveEnvironmentInfoResultMessage = {}  # type: ignore[typeddict-item]
    child_environment_info = el.find("EnvironmentInfo")
    if child_environment_info is not None:
        import capo_elastic_beanstalk.types.environment_info_description_list

        out["environment_info"] = (
            capo_elastic_beanstalk.types.environment_info_description_list._deserialize_query(
                child_environment_info
            )
        )
    return out
