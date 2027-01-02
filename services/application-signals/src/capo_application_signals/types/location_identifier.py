"""Generated from Smithy shape ``com.amazonaws.applicationsignals#LocationIdentifier``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_application_signals.errors import SerializationError
from capo_application_signals.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_application_signals.types.code_location


class LocationIdentifierCodeLocationMember(TypedDict, closed=True):
    CodeLocation: "capo_application_signals.types.code_location.CodeLocation"


class LocationIdentifierLocationHashMember(TypedDict, closed=True):
    LocationHash: "str"


LocationIdentifier: TypeAlias = (
    LocationIdentifierCodeLocationMember
    | LocationIdentifierLocationHashMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: LocationIdentifier) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"LocationIdentifier: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "CodeLocation" in value:
        import capo_application_signals.types.code_location

        return {
            "CodeLocation": capo_application_signals.types.code_location._serialize_json(
                value["CodeLocation"]
            )
        }
    elif "LocationHash" in value:
        return {"LocationHash": value["LocationHash"]}
    else:
        raise SerializationError("LocationIdentifier: no variant present")
