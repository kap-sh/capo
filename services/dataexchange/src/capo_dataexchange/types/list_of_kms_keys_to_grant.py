"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfKmsKeysToGrant``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.kms_key_to_grant

ListOfKmsKeysToGrant: TypeAlias = list[
    "capo_dataexchange.types.kms_key_to_grant.KmsKeyToGrant"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfKmsKeysToGrant) -> list:
    import capo_dataexchange.types.kms_key_to_grant

    out: list = []
    for item in value:
        out.append(capo_dataexchange.types.kms_key_to_grant._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfKmsKeysToGrant:
    import capo_dataexchange.types.kms_key_to_grant

    out: ListOfKmsKeysToGrant = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.kms_key_to_grant._deserialize_json(item))
    return out
