"""Generated from Smithy shape ``com.amazonaws.ivs#DestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.s3_destination_configuration


class DestinationConfiguration(TypedDict, closed=True):
    s3: NotRequired[
        "capo_ivs.types.s3_destination_configuration.S3DestinationConfiguration"
    ]
    """<p>An S3 destination configuration where recorded videos will be stored.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationConfiguration) -> dict:
    out: dict = {}
    if "s3" in value:
        import capo_ivs.types.s3_destination_configuration

        out["s3"] = capo_ivs.types.s3_destination_configuration._serialize_json(
            value["s3"]
        )
    return out


def _deserialize_json(data: dict) -> DestinationConfiguration:
    out: DestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("s3") is not None:
        import capo_ivs.types.s3_destination_configuration

        out["s3"] = capo_ivs.types.s3_destination_configuration._deserialize_json(
            data["s3"]
        )
    return out
