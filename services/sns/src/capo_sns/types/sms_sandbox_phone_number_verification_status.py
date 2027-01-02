"""Generated from Smithy shape ``com.amazonaws.sns#SMSSandboxPhoneNumberVerificationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_sns._protocol.xml import Element

"""Enum listing out all supported destination phone number verification statuses. The following enum values are supported. 1. PENDING : The destination phone number is pending verification. 2. VERIFIED : The destination phone number is verified."""
SMSSandboxPhoneNumberVerificationStatus: TypeAlias = Literal[
    "Pending",
    "Verified",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> SMSSandboxPhoneNumberVerificationStatus:
    return cast(SMSSandboxPhoneNumberVerificationStatus, text)


def _deserialize_query(el: Element) -> SMSSandboxPhoneNumberVerificationStatus:
    return _from_query_text(el.text or "")
