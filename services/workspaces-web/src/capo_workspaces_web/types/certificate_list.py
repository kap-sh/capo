"""Generated from Smithy shape ``com.amazonaws.workspacesweb#CertificateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.certificate_authority_body

CertificateList: TypeAlias = list[
    "capo_workspaces_web.types.certificate_authority_body.CertificateAuthorityBody"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CertificateList) -> list:
    import capo_workspaces_web.types.certificate_authority_body

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_web.types.certificate_authority_body._serialize_json(item)
        )
    return out
