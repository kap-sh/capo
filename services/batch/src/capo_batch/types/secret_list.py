"""Generated from Smithy shape ``com.amazonaws.batch#SecretList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.secret

SecretList: TypeAlias = list["capo_batch.types.secret.Secret"]


# --- restJson1 ser/de ---
def _serialize_json(value: SecretList) -> list:
    import capo_batch.types.secret

    out: list = []
    for item in value:
        out.append(capo_batch.types.secret._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SecretList:
    import capo_batch.types.secret

    out: SecretList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.secret._deserialize_json(item))
    return out
