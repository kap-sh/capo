"""Generated from Smithy shape ``com.amazonaws.identitystore#Groups``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_identitystore.types.group

Groups: TypeAlias = list["capo_identitystore.types.group.Group"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Groups:
    import capo_identitystore.types.group

    out: Groups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_identitystore.types.group._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Groups) -> list[Any]:
    import capo_identitystore.types.group

    return [capo_identitystore.types.group._redact_sensitive(item) for item in value]
