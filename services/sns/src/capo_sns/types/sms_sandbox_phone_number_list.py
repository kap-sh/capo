"""Generated from Smithy shape ``com.amazonaws.sns#SMSSandboxPhoneNumberList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.sms_sandbox_phone_number

SMSSandboxPhoneNumberList: TypeAlias = list[
    "capo_sns.types.sms_sandbox_phone_number.SMSSandboxPhoneNumber"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SMSSandboxPhoneNumberList:
    import capo_sns.types.sms_sandbox_phone_number

    out: SMSSandboxPhoneNumberList = []
    for child in el.findall("member"):
        out.append(capo_sns.types.sms_sandbox_phone_number._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SMSSandboxPhoneNumberList:
    import capo_sns.types.sms_sandbox_phone_number

    out: SMSSandboxPhoneNumberList = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.sms_sandbox_phone_number._deserialize_query(child))
    return out


def _redact_sensitive(value: SMSSandboxPhoneNumberList) -> list[Any]:
    import capo_sns.types.sms_sandbox_phone_number

    return [
        capo_sns.types.sms_sandbox_phone_number._redact_sensitive(item)
        for item in value
    ]
