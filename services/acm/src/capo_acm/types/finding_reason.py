"""Generated from Smithy shape ``com.amazonaws.acm#FindingReason``."""

from typing import Literal, TypeAlias, cast

"""Why a rule with more than one cause fired. A series is the set of certificates that one ACM certificate holds across renewals and reimports; its current certificates are the ones it holds now. Only NO_USAGE_EVIDENCE has more than one cause. It returns USAGE_NOT_OBSERVABLE, EXPIRED_NOT_IN_USE, or NOT_IN_USE. NO_VALID_CERTIFICATE, ACM_RENEWAL_OVERDUE, EXPIRING_SOON, and EXPIRED_CERTIFICATE_IN_USE return no reason. Values can be added; clients must accept values they do not know."""
FindingReason: TypeAlias = Literal[
    "USAGE_NOT_OBSERVABLE",
    "EXPIRED_NOT_IN_USE",
    "NOT_IN_USE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FindingReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> FindingReason:
    return cast(FindingReason, data)
