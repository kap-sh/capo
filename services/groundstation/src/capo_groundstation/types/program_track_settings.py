"""Generated from Smithy shape ``com.amazonaws.groundstation#ProgramTrackSettings``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_groundstation.errors import DeserializationError, SerializationError
from capo_groundstation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_groundstation.types.az_el_program_track_settings
    import capo_groundstation.types.oem_program_track_settings
    import capo_groundstation.types.tle_program_track_settings


class ProgramTrackSettingsAzElMember(TypedDict, closed=True):
    azEl: (
        "capo_groundstation.types.az_el_program_track_settings.AzElProgramTrackSettings"
    )


class ProgramTrackSettingsOemMember(TypedDict, closed=True):
    oem: "capo_groundstation.types.oem_program_track_settings.OemProgramTrackSettings"


class ProgramTrackSettingsTleMember(TypedDict, closed=True):
    tle: "capo_groundstation.types.tle_program_track_settings.TleProgramTrackSettings"


ProgramTrackSettings: TypeAlias = (
    ProgramTrackSettingsAzElMember
    | ProgramTrackSettingsOemMember
    | ProgramTrackSettingsTleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProgramTrackSettings) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProgramTrackSettings: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "azEl" in value:
        import capo_groundstation.types.az_el_program_track_settings

        return {
            "azEl": capo_groundstation.types.az_el_program_track_settings._serialize_json(
                value["azEl"]
            )
        }
    elif "oem" in value:
        import capo_groundstation.types.oem_program_track_settings

        return {
            "oem": capo_groundstation.types.oem_program_track_settings._serialize_json(
                value["oem"]
            )
        }
    elif "tle" in value:
        import capo_groundstation.types.tle_program_track_settings

        return {
            "tle": capo_groundstation.types.tle_program_track_settings._serialize_json(
                value["tle"]
            )
        }
    else:
        raise SerializationError("ProgramTrackSettings: no variant present")


def _deserialize_json(data: dict) -> ProgramTrackSettings:
    if data.get("azEl") is not None:
        import capo_groundstation.types.az_el_program_track_settings

        return {
            "azEl": capo_groundstation.types.az_el_program_track_settings._deserialize_json(
                data["azEl"]
            )
        }
    elif data.get("oem") is not None:
        import capo_groundstation.types.oem_program_track_settings

        return {
            "oem": capo_groundstation.types.oem_program_track_settings._deserialize_json(
                data["oem"]
            )
        }
    elif data.get("tle") is not None:
        import capo_groundstation.types.tle_program_track_settings

        return {
            "tle": capo_groundstation.types.tle_program_track_settings._deserialize_json(
                data["tle"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ProgramTrackSettings: no recognized variant key")
