"""Generated from Smithy shape ``com.amazonaws.codecommit#SymbolicLinkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.symbolic_link

SymbolicLinkList: TypeAlias = list["capo_codecommit.types.symbolic_link.SymbolicLink"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SymbolicLinkList:
    import capo_codecommit.types.symbolic_link

    out: SymbolicLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.symbolic_link._deserialize_aws_json_1_1(item))
    return out
