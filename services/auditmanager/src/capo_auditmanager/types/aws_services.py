"""Generated from Smithy shape ``com.amazonaws.auditmanager#AWSServices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.aws_service

AWSServices: TypeAlias = list["capo_auditmanager.types.aws_service.AWSService"]


# --- restJson1 ser/de ---
def _serialize_json(value: AWSServices) -> list:
    import capo_auditmanager.types.aws_service

    out: list = []
    for item in value:
        out.append(capo_auditmanager.types.aws_service._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AWSServices:
    import capo_auditmanager.types.aws_service

    out: AWSServices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.aws_service._deserialize_json(item))
    return out
