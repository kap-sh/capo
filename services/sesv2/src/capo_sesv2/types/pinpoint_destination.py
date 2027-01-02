"""Generated from Smithy shape ``com.amazonaws.sesv2#PinpointDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.amazon_resource_name


class PinpointDestination(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_sesv2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Pinpoint project to send email events to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PinpointDestination) -> dict:
    out: dict = {}
    if "application_arn" in value:
        out["ApplicationArn"] = value["application_arn"]
    return out


def _deserialize_json(data: dict) -> PinpointDestination:
    out: PinpointDestination = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationArn") is not None:
        out["application_arn"] = data["ApplicationArn"]
    return out
