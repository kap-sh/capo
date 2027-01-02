"""Generated from Smithy shape ``com.amazonaws.medialive#Scte35TimeSignalScheduleActionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_scte35_descriptor


class Scte35TimeSignalScheduleActionSettings(TypedDict, closed=True):
    scte35_descriptors: NotRequired[
        "capo_medialive.types.__list_of_scte35_descriptor.__listOfScte35Descriptor"
    ]
    """The list of SCTE-35 descriptors accompanying the SCTE-35 time_signal."""


# --- restJson1 ser/de ---
def _serialize_json(value: Scte35TimeSignalScheduleActionSettings) -> dict:
    out: dict = {}
    if "scte35_descriptors" in value:
        import capo_medialive.types.__list_of_scte35_descriptor

        out["scte35Descriptors"] = (
            capo_medialive.types.__list_of_scte35_descriptor._serialize_json(
                value["scte35_descriptors"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Scte35TimeSignalScheduleActionSettings:
    out: Scte35TimeSignalScheduleActionSettings = {}  # type: ignore[typeddict-item]
    if data.get("scte35Descriptors") is not None:
        import capo_medialive.types.__list_of_scte35_descriptor

        out["scte35_descriptors"] = (
            capo_medialive.types.__list_of_scte35_descriptor._deserialize_json(
                data["scte35Descriptors"]
            )
        )
    return out
