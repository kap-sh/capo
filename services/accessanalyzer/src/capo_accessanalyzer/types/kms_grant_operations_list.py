"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#KmsGrantOperationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.kms_grant_operation

KmsGrantOperationsList: TypeAlias = list[
    "capo_accessanalyzer.types.kms_grant_operation.KmsGrantOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KmsGrantOperationsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> KmsGrantOperationsList:
    return [item for item in data if item is not None]
