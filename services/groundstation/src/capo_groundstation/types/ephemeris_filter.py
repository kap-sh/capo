"""Generated from Smithy shape ``com.amazonaws.groundstation#EphemerisFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_groundstation.errors import SerializationError
from capo_groundstation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_groundstation.types.az_el_ephemeris_filter


class EphemerisFilterAzElMember(TypedDict, closed=True):
    azEl: "capo_groundstation.types.az_el_ephemeris_filter.AzElEphemerisFilter"


EphemerisFilter: TypeAlias = EphemerisFilterAzElMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: EphemerisFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EphemerisFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "azEl" in value:
        import capo_groundstation.types.az_el_ephemeris_filter

        return {
            "azEl": capo_groundstation.types.az_el_ephemeris_filter._serialize_json(
                value["azEl"]
            )
        }
    else:
        raise SerializationError("EphemerisFilter: no variant present")
