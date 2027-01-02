"""Generated from Smithy shape ``com.amazonaws.medialive#InferenceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_audio_feed_input
    import capo_medialive.types.__list_of_enrichment_method
    import capo_medialive.types.__string


class InferenceSettings(TypedDict, closed=True):
    feed_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of the feed resource that is associated with this channel. The feed is a resource in the Elemental Inference service."""
    audio_feed_inputs: NotRequired[
        "capo_medialive.types.__list_of_audio_feed_input.__listOfAudioFeedInput"
    ]
    """A list of audio feed inputs that map audio selectors in the channel to feed inputs on the associated Elemental Inference feed."""
    enrichment_methods: NotRequired[
        "capo_medialive.types.__list_of_enrichment_method.__listOfEnrichmentMethod"
    ]
    """The set of Contextual Metadata Enrichment methods enabled for this channel. Each method represents a specific way the channel will use the inference feed to augment its output with contextual metadata. An empty array (or omitting the field) disables enrichment. Order is not significant; duplicate values are not permitted."""


# --- restJson1 ser/de ---
def _serialize_json(value: InferenceSettings) -> dict:
    out: dict = {}
    if "feed_arn" in value:
        out["feedArn"] = value["feed_arn"]
    if "audio_feed_inputs" in value:
        import capo_medialive.types.__list_of_audio_feed_input

        out["audioFeedInputs"] = (
            capo_medialive.types.__list_of_audio_feed_input._serialize_json(
                value["audio_feed_inputs"]
            )
        )
    if "enrichment_methods" in value:
        import capo_medialive.types.__list_of_enrichment_method

        out["enrichmentMethods"] = (
            capo_medialive.types.__list_of_enrichment_method._serialize_json(
                value["enrichment_methods"]
            )
        )
    return out
