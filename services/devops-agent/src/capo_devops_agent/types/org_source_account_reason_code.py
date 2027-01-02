"""Generated from Smithy shape ``com.amazonaws.devopsagent#OrgSourceAccountReasonCode``."""

from typing import Literal, TypeAlias, cast

OrgSourceAccountReasonCode: TypeAlias = Literal[
    "accountSuspended",
    "accountNotInScope",
    "managementAccountNotSupported",
    "stackInstanceInoperable",
    "accessDenied",
    "deploymentFailed",
    "secondaryAccountLimitExceeded",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrgSourceAccountReasonCode) -> str:
    return value


def _deserialize_json(data: str) -> OrgSourceAccountReasonCode:
    return cast(OrgSourceAccountReasonCode, data)
