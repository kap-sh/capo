"""Generated from Smithy shape ``com.amazonaws.acm#LifecycleManagementStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether Certificate actions for organizations are on. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Values can be added; clients must accept values they do not know."""
LifecycleManagementStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LifecycleManagementStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> LifecycleManagementStatus:
    return cast(LifecycleManagementStatus, data)
