"""Generated from Smithy shape ``com.amazonaws.sesv2#PutAccountSuppressionAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.suppression_list_reasons
    import capo_sesv2.types.suppression_validation_attributes


class PutAccountSuppressionAttributesRequest(TypedDict, closed=True):
    suppressed_reasons: NotRequired[
        "capo_sesv2.types.suppression_list_reasons.SuppressionListReasons"
    ]
    """<p>A list that contains the reasons that email addresses will be automatically added to the suppression list for your account. This list can contain any or all of the following:</p> <ul> <li> <p> <code>COMPLAINT</code> – Amazon SES adds an email address to the suppression list for your account when a message sent to that address results in a complaint.</p> </li> <li> <p> <code>BOUNCE</code> – Amazon SES adds an email address to the suppression list for your account when a message sent to that address results in a hard bounce.</p> </li> </ul>"""
    validation_attributes: NotRequired[
        "capo_sesv2.types.suppression_validation_attributes.SuppressionValidationAttributes"
    ]
    """<p>An object that contains additional suppression attributes for your account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutAccountSuppressionAttributesRequest) -> dict:
    out: dict = {}
    if "suppressed_reasons" in value:
        import capo_sesv2.types.suppression_list_reasons

        out["SuppressedReasons"] = (
            capo_sesv2.types.suppression_list_reasons._serialize_json(
                value["suppressed_reasons"]
            )
        )
    if "validation_attributes" in value:
        import capo_sesv2.types.suppression_validation_attributes

        out["ValidationAttributes"] = (
            capo_sesv2.types.suppression_validation_attributes._serialize_json(
                value["validation_attributes"]
            )
        )
    return out
