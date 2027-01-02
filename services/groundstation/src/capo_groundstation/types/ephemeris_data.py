"""Generated from Smithy shape ``com.amazonaws.groundstation#EphemerisData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_groundstation.errors import SerializationError
from capo_groundstation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_groundstation.types.az_el_ephemeris
    import capo_groundstation.types.oem_ephemeris
    import capo_groundstation.types.tle_ephemeris


class EphemerisDataTleMember(TypedDict, closed=True):
    tle: "capo_groundstation.types.tle_ephemeris.TLEEphemeris"


class EphemerisDataOemMember(TypedDict, closed=True):
    oem: "capo_groundstation.types.oem_ephemeris.OEMEphemeris"


class EphemerisDataAzElMember(TypedDict, closed=True):
    azEl: "capo_groundstation.types.az_el_ephemeris.AzElEphemeris"


EphemerisData: TypeAlias = (
    EphemerisDataTleMember
    | EphemerisDataOemMember
    | EphemerisDataAzElMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EphemerisData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EphemerisData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "tle" in value:
        import capo_groundstation.types.tle_ephemeris

        return {
            "tle": capo_groundstation.types.tle_ephemeris._serialize_json(value["tle"])
        }
    elif "oem" in value:
        import capo_groundstation.types.oem_ephemeris

        return {
            "oem": capo_groundstation.types.oem_ephemeris._serialize_json(value["oem"])
        }
    elif "azEl" in value:
        import capo_groundstation.types.az_el_ephemeris

        return {
            "azEl": capo_groundstation.types.az_el_ephemeris._serialize_json(
                value["azEl"]
            )
        }
    else:
        raise SerializationError("EphemerisData: no variant present")
