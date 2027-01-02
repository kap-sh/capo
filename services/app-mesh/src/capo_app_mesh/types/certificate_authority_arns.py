"""Generated from Smithy shape ``com.amazonaws.appmesh#CertificateAuthorityArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.arn

CertificateAuthorityArns: TypeAlias = list["capo_app_mesh.types.arn.Arn"]


# --- restJson1 ser/de ---
def _serialize_json(value: CertificateAuthorityArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> CertificateAuthorityArns:
    return [item for item in data if item is not None]
