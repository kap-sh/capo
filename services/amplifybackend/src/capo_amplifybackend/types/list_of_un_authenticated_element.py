"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListOfUnAuthenticatedElement``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifybackend.types.un_authenticated_element

ListOfUnAuthenticatedElement: TypeAlias = list[
    "capo_amplifybackend.types.un_authenticated_element.UnAuthenticatedElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfUnAuthenticatedElement) -> list:
    import capo_amplifybackend.types.un_authenticated_element

    out: list = []
    for item in value:
        out.append(
            capo_amplifybackend.types.un_authenticated_element._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ListOfUnAuthenticatedElement:
    import capo_amplifybackend.types.un_authenticated_element

    out: ListOfUnAuthenticatedElement = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifybackend.types.un_authenticated_element._deserialize_json(item)
        )
    return out
