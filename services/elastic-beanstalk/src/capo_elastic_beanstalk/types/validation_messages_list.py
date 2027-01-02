"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ValidationMessagesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.validation_message

ValidationMessagesList: TypeAlias = list[
    "capo_elastic_beanstalk.types.validation_message.ValidationMessage"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidationMessagesList:
    import capo_elastic_beanstalk.types.validation_message

    out: ValidationMessagesList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.validation_message._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ValidationMessagesList:
    import capo_elastic_beanstalk.types.validation_message

    out: ValidationMessagesList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.validation_message._deserialize_query(child)
        )
    return out
