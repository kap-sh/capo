"""Generated from Smithy shape ``com.amazonaws.support#CcEmailAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.cc_email_address

CcEmailAddressList: TypeAlias = list[
    "capo_support.types.cc_email_address.CcEmailAddress"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CcEmailAddressList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> CcEmailAddressList:
    return [item for item in data if item is not None]
