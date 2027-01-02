"""Generated from Smithy shape ``com.amazonaws.securityir#AWSAccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.aws_account_id

AWSAccountIds: TypeAlias = list["capo_security_ir.types.aws_account_id.AWSAccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AWSAccountIds) -> list:
    return list(value)
