"""Generated from Smithy shape ``com.amazonaws.lightsail#GetContactMethodsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.contact_methods_list


class GetContactMethodsResult(TypedDict, closed=True):
    contact_methods: NotRequired[
        "capo_lightsail.types.contact_methods_list.ContactMethodsList"
    ]
    """<p>An array of objects that describe the contact methods.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContactMethodsResult:
    out: GetContactMethodsResult = {}  # type: ignore[typeddict-item]
    if data.get("contactMethods") is not None:
        import capo_lightsail.types.contact_methods_list

        out["contact_methods"] = (
            capo_lightsail.types.contact_methods_list._deserialize_aws_json_1_1(
                data["contactMethods"]
            )
        )
    return out
