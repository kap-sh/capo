"""Generated from Smithy shape ``com.amazonaws.organizations#Parents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.parent

Parents: TypeAlias = list["capo_organizations.types.parent.Parent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Parents:
    import capo_organizations.types.parent

    out: Parents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_organizations.types.parent._deserialize_aws_json_1_1(item))
    return out
