"""Generated from Smithy shape ``com.amazonaws.medialive#Scte35Descriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.scte35_descriptor_settings


class Scte35Descriptor(TypedDict, closed=True):
    scte35_descriptor_settings: NotRequired[
        "capo_medialive.types.scte35_descriptor_settings.Scte35DescriptorSettings"
    ]
    """SCTE-35 Descriptor Settings."""


# --- restJson1 ser/de ---
def _serialize_json(value: Scte35Descriptor) -> dict:
    out: dict = {}
    if "scte35_descriptor_settings" in value:
        import capo_medialive.types.scte35_descriptor_settings

        out["scte35DescriptorSettings"] = (
            capo_medialive.types.scte35_descriptor_settings._serialize_json(
                value["scte35_descriptor_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Scte35Descriptor:
    out: Scte35Descriptor = {}  # type: ignore[typeddict-item]
    if data.get("scte35DescriptorSettings") is not None:
        import capo_medialive.types.scte35_descriptor_settings

        out["scte35_descriptor_settings"] = (
            capo_medialive.types.scte35_descriptor_settings._deserialize_json(
                data["scte35DescriptorSettings"]
            )
        )
    return out
