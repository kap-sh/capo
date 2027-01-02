"""Generated from Smithy shape ``com.amazonaws.lightsail#GetContactMethodsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.contact_protocols_list


class GetContactMethodsRequest(TypedDict, closed=True):
    protocols: NotRequired[
        "capo_lightsail.types.contact_protocols_list.ContactProtocolsList"
    ]
    """<p>The protocols used to send notifications, such as <code>Email</code>, or <code>SMS</code> (text messaging).</p> <p>Specify a protocol in your request to return information about a specific contact method protocol.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetContactMethodsRequest) -> dict:
    out: dict = {}
    if "protocols" in value:
        import capo_lightsail.types.contact_protocols_list

        out["protocols"] = (
            capo_lightsail.types.contact_protocols_list._serialize_aws_json_1_1(
                value["protocols"]
            )
        )
    return out
