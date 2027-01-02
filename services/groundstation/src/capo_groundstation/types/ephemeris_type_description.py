"""Generated from Smithy shape ``com.amazonaws.groundstation#EphemerisTypeDescription``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_groundstation.errors import DeserializationError
from capo_groundstation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_groundstation.types.ephemeris_description


class EphemerisTypeDescriptionTleMember(TypedDict, closed=True):
    tle: "capo_groundstation.types.ephemeris_description.EphemerisDescription"


class EphemerisTypeDescriptionOemMember(TypedDict, closed=True):
    oem: "capo_groundstation.types.ephemeris_description.EphemerisDescription"


class EphemerisTypeDescriptionAzElMember(TypedDict, closed=True):
    azEl: "capo_groundstation.types.ephemeris_description.EphemerisDescription"


EphemerisTypeDescription: TypeAlias = (
    EphemerisTypeDescriptionTleMember
    | EphemerisTypeDescriptionOemMember
    | EphemerisTypeDescriptionAzElMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EphemerisTypeDescription:
    if data.get("tle") is not None:
        import capo_groundstation.types.ephemeris_description

        return {
            "tle": capo_groundstation.types.ephemeris_description._deserialize_json(
                data["tle"]
            )
        }
    elif data.get("oem") is not None:
        import capo_groundstation.types.ephemeris_description

        return {
            "oem": capo_groundstation.types.ephemeris_description._deserialize_json(
                data["oem"]
            )
        }
    elif data.get("azEl") is not None:
        import capo_groundstation.types.ephemeris_description

        return {
            "azEl": capo_groundstation.types.ephemeris_description._deserialize_json(
                data["azEl"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EphemerisTypeDescription: no recognized variant key"
        )
