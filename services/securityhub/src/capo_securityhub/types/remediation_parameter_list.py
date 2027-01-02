"""Generated from Smithy shape ``com.amazonaws.securityhub#RemediationParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.remediation_parameter

RemediationParameterList: TypeAlias = list[
    "capo_securityhub.types.remediation_parameter.RemediationParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RemediationParameterList:
    import capo_securityhub.types.remediation_parameter

    out: RemediationParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.remediation_parameter._deserialize_json(item))
    return out
