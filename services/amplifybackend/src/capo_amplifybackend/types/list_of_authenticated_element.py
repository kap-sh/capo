"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListOfAuthenticatedElement``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifybackend.types.authenticated_element

ListOfAuthenticatedElement: TypeAlias = list[
    "capo_amplifybackend.types.authenticated_element.AuthenticatedElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfAuthenticatedElement) -> list:
    import capo_amplifybackend.types.authenticated_element

    out: list = []
    for item in value:
        out.append(
            capo_amplifybackend.types.authenticated_element._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ListOfAuthenticatedElement:
    import capo_amplifybackend.types.authenticated_element

    out: ListOfAuthenticatedElement = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifybackend.types.authenticated_element._deserialize_json(item)
        )
    return out
