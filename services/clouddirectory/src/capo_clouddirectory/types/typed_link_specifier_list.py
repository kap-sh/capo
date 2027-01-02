"""Generated from Smithy shape ``com.amazonaws.clouddirectory#TypedLinkSpecifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.typed_link_specifier

TypedLinkSpecifierList: TypeAlias = list[
    "capo_clouddirectory.types.typed_link_specifier.TypedLinkSpecifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TypedLinkSpecifierList:
    import capo_clouddirectory.types.typed_link_specifier

    out: TypedLinkSpecifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_clouddirectory.types.typed_link_specifier._deserialize_json(item)
        )
    return out
