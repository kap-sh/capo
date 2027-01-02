"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationSettingsValidationMessages``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.validation_messages_list


class ConfigurationSettingsValidationMessages(TypedDict, closed=True):
    messages: NotRequired[
        "capo_elastic_beanstalk.types.validation_messages_list.ValidationMessagesList"
    ]
    """<p> A list of <a>ValidationMessage</a>. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ConfigurationSettingsValidationMessages:
    out: ConfigurationSettingsValidationMessages = {}  # type: ignore[typeddict-item]
    child_messages = el.find("Messages")
    if child_messages is not None:
        import capo_elastic_beanstalk.types.validation_messages_list

        out["messages"] = (
            capo_elastic_beanstalk.types.validation_messages_list._deserialize_query(
                child_messages
            )
        )
    return out
