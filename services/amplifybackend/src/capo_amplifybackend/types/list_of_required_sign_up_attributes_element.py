"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListOfRequiredSignUpAttributesElement``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifybackend.types.required_sign_up_attributes_element

ListOfRequiredSignUpAttributesElement: TypeAlias = list[
    "capo_amplifybackend.types.required_sign_up_attributes_element.RequiredSignUpAttributesElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfRequiredSignUpAttributesElement) -> list:
    import capo_amplifybackend.types.required_sign_up_attributes_element

    out: list = []
    for item in value:
        out.append(
            capo_amplifybackend.types.required_sign_up_attributes_element._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ListOfRequiredSignUpAttributesElement:
    import capo_amplifybackend.types.required_sign_up_attributes_element

    out: ListOfRequiredSignUpAttributesElement = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifybackend.types.required_sign_up_attributes_element._deserialize_json(
                item
            )
        )
    return out
