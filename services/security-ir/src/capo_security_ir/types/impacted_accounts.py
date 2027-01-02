"""Generated from Smithy shape ``com.amazonaws.securityir#ImpactedAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.aws_account_id

ImpactedAccounts: TypeAlias = list["capo_security_ir.types.aws_account_id.AWSAccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: ImpactedAccounts) -> list:
    return list(value)


def _deserialize_json(data: list) -> ImpactedAccounts:
    return [item for item in data if item is not None]
