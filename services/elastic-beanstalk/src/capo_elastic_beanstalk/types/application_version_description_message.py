"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ApplicationVersionDescriptionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_version_description


class ApplicationVersionDescriptionMessage(TypedDict, closed=True):
    application_version: NotRequired[
        "capo_elastic_beanstalk.types.application_version_description.ApplicationVersionDescription"
    ]
    """<p> The <a>ApplicationVersionDescription</a> of the application version. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ApplicationVersionDescriptionMessage:
    out: ApplicationVersionDescriptionMessage = {}  # type: ignore[typeddict-item]
    child_application_version = el.find("ApplicationVersion")
    if child_application_version is not None:
        import capo_elastic_beanstalk.types.application_version_description

        out["application_version"] = (
            capo_elastic_beanstalk.types.application_version_description._deserialize_query(
                child_application_version
            )
        )
    return out
