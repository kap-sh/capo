"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4Bed``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.ac4_bitstream_mode
    import capo_medialive.types.ac4_coding_mode


class Ac4Bed(TypedDict, closed=True):
    bitstream_mode: NotRequired[
        "capo_medialive.types.ac4_bitstream_mode.Ac4BitstreamMode"
    ]
    """The bitstream mode, which indicates the audio service the program carries, such as a complete main program."""
    coding_mode: NotRequired["capo_medialive.types.ac4_coding_mode.Ac4CodingMode"]
    """AC-4 coding mode. Determines the number of output channels."""


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4Bed) -> dict:
    out: dict = {}
    if "bitstream_mode" in value:
        import capo_medialive.types.ac4_bitstream_mode

        out["bitstreamMode"] = capo_medialive.types.ac4_bitstream_mode._serialize_json(
            value["bitstream_mode"]
        )
    if "coding_mode" in value:
        import capo_medialive.types.ac4_coding_mode

        out["codingMode"] = capo_medialive.types.ac4_coding_mode._serialize_json(
            value["coding_mode"]
        )
    return out


def _deserialize_json(data: dict) -> Ac4Bed:
    out: Ac4Bed = {}  # type: ignore[typeddict-item]
    if data.get("bitstreamMode") is not None:
        import capo_medialive.types.ac4_bitstream_mode

        out["bitstream_mode"] = (
            capo_medialive.types.ac4_bitstream_mode._deserialize_json(
                data["bitstreamMode"]
            )
        )
    if data.get("codingMode") is not None:
        import capo_medialive.types.ac4_coding_mode

        out["coding_mode"] = capo_medialive.types.ac4_coding_mode._deserialize_json(
            data["codingMode"]
        )
    return out
