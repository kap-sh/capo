"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsSecurityFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_security_finding

AwsSecurityFindingList: TypeAlias = list[
    "capo_securityhub.types.aws_security_finding.AwsSecurityFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AwsSecurityFindingList:
    import capo_securityhub.types.aws_security_finding

    out: AwsSecurityFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.aws_security_finding._deserialize_json(item))
    return out
