"""Generated from Smithy shape ``com.amazonaws.cloudformation#RegisterTypeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.registration_token


class RegisterTypeOutput(TypedDict, closed=True):
    registration_token: NotRequired[
        "capo_cloudformation.types.registration_token.RegistrationToken"
    ]
    """<p>The identifier for this registration request.</p> <p>Use this registration token when calling <a>DescribeTypeRegistration</a>, which returns information about the status and IDs of the extension registration.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RegisterTypeOutput:
    out: RegisterTypeOutput = {}  # type: ignore[typeddict-item]
    child_registration_token = el.find("RegistrationToken")
    if child_registration_token is not None:
        out["registration_token"] = str(child_registration_token.text or "")
    return out
