"""Generated from Smithy shape ``com.amazonaws.storagegateway#LdapTransport``."""

from typing import Literal, TypeAlias, cast

LdapTransport: TypeAlias = Literal[
    "LDAP",
    "LDAPS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LdapTransport) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> LdapTransport:
    return cast(LdapTransport, data)
