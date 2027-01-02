"""Generated from Smithy shape ``com.amazonaws.workspacesweb#CertificateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.certificate_summary

CertificateSummaryList: TypeAlias = list[
    "capo_workspaces_web.types.certificate_summary.CertificateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CertificateSummaryList:
    import capo_workspaces_web.types.certificate_summary

    out: CertificateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.certificate_summary._deserialize_json(item)
        )
    return out
