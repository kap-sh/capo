"""Generated from Smithy shape ``com.amazonaws.securityhub#ImportFindingsErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.import_findings_error

ImportFindingsErrorList: TypeAlias = list[
    "capo_securityhub.types.import_findings_error.ImportFindingsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportFindingsErrorList:
    import capo_securityhub.types.import_findings_error

    out: ImportFindingsErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.import_findings_error._deserialize_json(item))
    return out
