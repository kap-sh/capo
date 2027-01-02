"""Generated from Smithy shape ``com.amazonaws.devicefarm#Offering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_platform
    import capo_device_farm.types.message
    import capo_device_farm.types.offering_identifier
    import capo_device_farm.types.offering_type
    import capo_device_farm.types.recurring_charges


class Offering(TypedDict, closed=True):
    id: NotRequired["capo_device_farm.types.offering_identifier.OfferingIdentifier"]
    """<p>The ID that corresponds to a device offering.</p>"""
    description: NotRequired["capo_device_farm.types.message.Message"]
    """<p>A string that describes the offering.</p>"""
    type: NotRequired["capo_device_farm.types.offering_type.OfferingType"]
    """<p>The type of offering (for example, <code>RECURRING</code>) for a device.</p>"""
    platform: NotRequired["capo_device_farm.types.device_platform.DevicePlatform"]
    """<p>The platform of the device (for example, <code>ANDROID</code> or <code>IOS</code>).</p>"""
    recurring_charges: NotRequired[
        "capo_device_farm.types.recurring_charges.RecurringCharges"
    ]
    """<p>Specifies whether there are recurring charges for the offering.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Offering:
    out: Offering = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("type") is not None:
        import capo_device_farm.types.offering_type

        out["type"] = capo_device_farm.types.offering_type._deserialize_aws_json_1_1(
            data["type"]
        )
    if data.get("platform") is not None:
        import capo_device_farm.types.device_platform

        out["platform"] = (
            capo_device_farm.types.device_platform._deserialize_aws_json_1_1(
                data["platform"]
            )
        )
    if data.get("recurringCharges") is not None:
        import capo_device_farm.types.recurring_charges

        out["recurring_charges"] = (
            capo_device_farm.types.recurring_charges._deserialize_aws_json_1_1(
                data["recurringCharges"]
            )
        )
    return out
