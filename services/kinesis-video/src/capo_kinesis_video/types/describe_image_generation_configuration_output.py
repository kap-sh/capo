"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeImageGenerationConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.image_generation_configuration


class DescribeImageGenerationConfigurationOutput(TypedDict, closed=True):
    image_generation_configuration: NotRequired[
        "capo_kinesis_video.types.image_generation_configuration.ImageGenerationConfiguration"
    ]
    """<p>The structure that contains the information required for the Kinesis video stream (KVS) images delivery. If this structure is null, the configuration will be deleted from the stream.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeImageGenerationConfigurationOutput:
    out: DescribeImageGenerationConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("ImageGenerationConfiguration") is not None:
        import capo_kinesis_video.types.image_generation_configuration

        out["image_generation_configuration"] = (
            capo_kinesis_video.types.image_generation_configuration._deserialize_json(
                data["ImageGenerationConfiguration"]
            )
        )
    return out
