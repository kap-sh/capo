"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AudienceDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanroomsml.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanroomsml.types.s3_config_map


class AudienceDestination(TypedDict, closed=True):
    s3_destination: "capo_cleanroomsml.types.s3_config_map.S3ConfigMap"
    """<p>The Amazon S3 bucket and path for the configured audience.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AudienceDestination) -> dict:
    out: dict = {}
    import capo_cleanroomsml.types.s3_config_map

    out["s3Destination"] = capo_cleanroomsml.types.s3_config_map._serialize_json(
        value["s3_destination"]
    )
    return out


def _deserialize_json(data: dict) -> AudienceDestination:
    out: AudienceDestination = {}  # type: ignore[typeddict-item]
    if data.get("s3Destination") is not None:
        import capo_cleanroomsml.types.s3_config_map

        out["s3_destination"] = capo_cleanroomsml.types.s3_config_map._deserialize_json(
            data["s3Destination"]
        )
    else:
        raise DeserializationError("AudienceDestination.s3_destination required")
    return out
