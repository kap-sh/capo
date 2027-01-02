"""Generated from Smithy shape ``com.amazonaws.organizations#Roots``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.root

Roots: TypeAlias = list["capo_organizations.types.root.Root"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Roots:
    import capo_organizations.types.root

    out: Roots = []
    for item in data:
        if item is None:
            continue
        out.append(capo_organizations.types.root._deserialize_aws_json_1_1(item))
    return out
