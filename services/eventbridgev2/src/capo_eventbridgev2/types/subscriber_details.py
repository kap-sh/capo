"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#SubscriberDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.msk_details


class SubscriberDetails(TypedDict, closed=True):
    msk_details: NotRequired["capo_eventbridgev2.types.msk_details.MskDetails"]
    """<p>Values EventBridge manages for a subscriber that targets an Amazon MSK cluster.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SubscriberDetails) -> dict:
    out: dict = {}
    if "msk_details" in value:
        import capo_eventbridgev2.types.msk_details

        out["MskDetails"] = capo_eventbridgev2.types.msk_details.serialize_cbor(
            value["msk_details"]
        )
    return out


def deserialize_cbor(data: dict) -> SubscriberDetails:
    out: SubscriberDetails = {}  # type: ignore[typeddict-item]
    if data.get("MskDetails") is not None:
        import capo_eventbridgev2.types.msk_details

        out["msk_details"] = capo_eventbridgev2.types.msk_details.deserialize_cbor(
            data["MskDetails"]
        )
    return out
