"""Generated from Smithy shape ``com.amazonaws.medialive#MediaPackageAdditionalDestinations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.output_location_ref


class MediaPackageAdditionalDestinations(TypedDict, closed=True):
    destination: NotRequired[
        "capo_medialive.types.output_location_ref.OutputLocationRef"
    ]
    """The destination location"""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaPackageAdditionalDestinations) -> dict:
    out: dict = {}
    if "destination" in value:
        import capo_medialive.types.output_location_ref

        out["destination"] = capo_medialive.types.output_location_ref._serialize_json(
            value["destination"]
        )
    return out


def _deserialize_json(data: dict) -> MediaPackageAdditionalDestinations:
    out: MediaPackageAdditionalDestinations = {}  # type: ignore[typeddict-item]
    if data.get("destination") is not None:
        import capo_medialive.types.output_location_ref

        out["destination"] = capo_medialive.types.output_location_ref._deserialize_json(
            data["destination"]
        )
    return out
