"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchImportFindingsRequestFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_security_finding

BatchImportFindingsRequestFindingList: TypeAlias = list[
    "capo_securityhub.types.aws_security_finding.AwsSecurityFinding"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchImportFindingsRequestFindingList) -> list:
    import capo_securityhub.types.aws_security_finding

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.aws_security_finding._serialize_json(item))
    return out
