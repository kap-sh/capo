"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#LogPublishingOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.log_publishing_option
    import capo_elasticsearch_service.types.log_type

LogPublishingOptions: TypeAlias = dict[
    "capo_elasticsearch_service.types.log_type.LogType",
    "capo_elasticsearch_service.types.log_publishing_option.LogPublishingOption",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: LogPublishingOptions) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_elasticsearch_service.types.log_publishing_option
        import capo_elasticsearch_service.types.log_type

        out[capo_elasticsearch_service.types.log_type._serialize_json(key)] = (
            capo_elasticsearch_service.types.log_publishing_option._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> LogPublishingOptions:
    out: LogPublishingOptions = {}
    for key, value in data.items():
        import capo_elasticsearch_service.types.log_type

        if value is None:
            continue
        import capo_elasticsearch_service.types.log_publishing_option

        out[capo_elasticsearch_service.types.log_type._deserialize_json(key)] = (
            capo_elasticsearch_service.types.log_publishing_option._deserialize_json(
                value
            )
        )
    return out
