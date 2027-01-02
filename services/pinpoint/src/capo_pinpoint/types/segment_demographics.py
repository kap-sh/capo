"""Generated from Smithy shape ``com.amazonaws.pinpoint#SegmentDemographics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.set_dimension


class SegmentDemographics(TypedDict, closed=True):
    app_version: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The app version criteria for the segment.</p>"""
    channel: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The channel criteria for the segment.</p>"""
    device_type: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The device type criteria for the segment.</p>"""
    make: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The device make criteria for the segment.</p>"""
    model: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The device model criteria for the segment.</p>"""
    platform: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The device platform criteria for the segment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentDemographics) -> dict:
    out: dict = {}
    if "app_version" in value:
        import capo_pinpoint.types.set_dimension

        out["AppVersion"] = capo_pinpoint.types.set_dimension._serialize_json(
            value["app_version"]
        )
    if "channel" in value:
        import capo_pinpoint.types.set_dimension

        out["Channel"] = capo_pinpoint.types.set_dimension._serialize_json(
            value["channel"]
        )
    if "device_type" in value:
        import capo_pinpoint.types.set_dimension

        out["DeviceType"] = capo_pinpoint.types.set_dimension._serialize_json(
            value["device_type"]
        )
    if "make" in value:
        import capo_pinpoint.types.set_dimension

        out["Make"] = capo_pinpoint.types.set_dimension._serialize_json(value["make"])
    if "model" in value:
        import capo_pinpoint.types.set_dimension

        out["Model"] = capo_pinpoint.types.set_dimension._serialize_json(value["model"])
    if "platform" in value:
        import capo_pinpoint.types.set_dimension

        out["Platform"] = capo_pinpoint.types.set_dimension._serialize_json(
            value["platform"]
        )
    return out


def _deserialize_json(data: dict) -> SegmentDemographics:
    out: SegmentDemographics = {}  # type: ignore[typeddict-item]
    if data.get("AppVersion") is not None:
        import capo_pinpoint.types.set_dimension

        out["app_version"] = capo_pinpoint.types.set_dimension._deserialize_json(
            data["AppVersion"]
        )
    if data.get("Channel") is not None:
        import capo_pinpoint.types.set_dimension

        out["channel"] = capo_pinpoint.types.set_dimension._deserialize_json(
            data["Channel"]
        )
    if data.get("DeviceType") is not None:
        import capo_pinpoint.types.set_dimension

        out["device_type"] = capo_pinpoint.types.set_dimension._deserialize_json(
            data["DeviceType"]
        )
    if data.get("Make") is not None:
        import capo_pinpoint.types.set_dimension

        out["make"] = capo_pinpoint.types.set_dimension._deserialize_json(data["Make"])
    if data.get("Model") is not None:
        import capo_pinpoint.types.set_dimension

        out["model"] = capo_pinpoint.types.set_dimension._deserialize_json(
            data["Model"]
        )
    if data.get("Platform") is not None:
        import capo_pinpoint.types.set_dimension

        out["platform"] = capo_pinpoint.types.set_dimension._deserialize_json(
            data["Platform"]
        )
    return out
