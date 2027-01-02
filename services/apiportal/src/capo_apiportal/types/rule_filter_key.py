"""Generated from Smithy shape ``com.amazonaws.apiportal#RuleFilterKey``."""

from typing import Literal, TypeAlias, cast

"""The Managed API attribute a RuleFilter compares against. RESOURCE_ARN - apiSignature.resourceArn HOST - apiSignature.hostname METHOD - apiSignature.method, so values must be HttpMethod names PATH - apiSignature.path PORT - apiSignature.port, compared as its decimal string, so values must be 0-65535 with no leading zeros ACCOUNT - the account hosting the API, which for an ORGANIZATION-scoped Managed API is the member account rather than the account that created it"""
RuleFilterKey: TypeAlias = Literal[
    "RESOURCE_ARN",
    "HOST",
    "METHOD",
    "PATH",
    "PORT",
    "ACCOUNT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleFilterKey) -> str:
    return value


def _deserialize_json(data: str) -> RuleFilterKey:
    return cast(RuleFilterKey, data)
