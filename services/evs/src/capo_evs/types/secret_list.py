"""Generated from Smithy shape ``com.amazonaws.evs#SecretList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.secret

SecretList: TypeAlias = list["capo_evs.types.secret.Secret"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SecretList:
    import capo_evs.types.secret

    out: SecretList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.secret._deserialize_aws_json_1_0(item))
    return out
