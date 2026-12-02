"""Generated from Smithy shape ``com.amazonaws.acm#FindingRuleId``."""

from typing import Literal, TypeAlias, cast

"""The rule that produced a finding. A series is the set of certificates that one ACM certificate holds across renewals and reimports; its current certificates are the ones it holds now. Values can be added; clients must accept values they do not know."""
FindingRuleId: TypeAlias = Literal[
    "NO_VALID_CERTIFICATE",
    "ACM_RENEWAL_OVERDUE",
    "EXPIRING_SOON",
    "NO_USAGE_EVIDENCE",
    "EXPIRED_CERTIFICATE_IN_USE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FindingRuleId) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> FindingRuleId:
    return cast(FindingRuleId, data)
