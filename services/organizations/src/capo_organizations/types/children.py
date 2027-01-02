"""Generated from Smithy shape ``com.amazonaws.organizations#Children``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.child

Children: TypeAlias = list["capo_organizations.types.child.Child"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Children:
    import capo_organizations.types.child

    out: Children = []
    for item in data:
        if item is None:
            continue
        out.append(capo_organizations.types.child._deserialize_aws_json_1_1(item))
    return out
