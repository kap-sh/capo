"""Generated from Smithy shape ``com.amazonaws.sns#PhoneNumberInformationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.phone_number_information

PhoneNumberInformationList: TypeAlias = list[
    "capo_sns.types.phone_number_information.PhoneNumberInformation"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PhoneNumberInformationList:
    import capo_sns.types.phone_number_information

    out: PhoneNumberInformationList = []
    for child in el.findall("member"):
        out.append(capo_sns.types.phone_number_information._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PhoneNumberInformationList:
    import capo_sns.types.phone_number_information

    out: PhoneNumberInformationList = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.phone_number_information._deserialize_query(child))
    return out


def _redact_sensitive(value: PhoneNumberInformationList) -> list[Any]:
    import capo_sns.types.phone_number_information

    return [
        capo_sns.types.phone_number_information._redact_sensitive(item)
        for item in value
    ]
