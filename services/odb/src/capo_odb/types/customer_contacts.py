"""Generated from Smithy shape ``com.amazonaws.odb#CustomerContacts``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.customer_contact

CustomerContacts: TypeAlias = list["capo_odb.types.customer_contact.CustomerContact"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CustomerContacts) -> list:
    import capo_odb.types.customer_contact

    out: list = []
    for item in value:
        out.append(capo_odb.types.customer_contact._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> CustomerContacts:
    import capo_odb.types.customer_contact

    out: CustomerContacts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_odb.types.customer_contact._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: CustomerContacts) -> list[Any]:
    import capo_odb.types.customer_contact

    return [capo_odb.types.customer_contact._redact_sensitive(item) for item in value]
