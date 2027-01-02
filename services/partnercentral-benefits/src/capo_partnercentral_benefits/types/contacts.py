"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#Contacts``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.contact

Contacts: TypeAlias = list["capo_partnercentral_benefits.types.contact.Contact"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Contacts) -> list:
    import capo_partnercentral_benefits.types.contact

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.contact._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> Contacts:
    import capo_partnercentral_benefits.types.contact

    out: Contacts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_benefits.types.contact._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: Contacts) -> list[Any]:
    import capo_partnercentral_benefits.types.contact

    return [
        capo_partnercentral_benefits.types.contact._redact_sensitive(item)
        for item in value
    ]
