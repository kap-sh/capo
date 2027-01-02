"""Generated from Smithy shape ``com.amazonaws.firehose#DestinationDescriptionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.destination_description

DestinationDescriptionList: TypeAlias = list[
    "capo_firehose.types.destination_description.DestinationDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DestinationDescriptionList:
    import capo_firehose.types.destination_description

    out: DestinationDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_firehose.types.destination_description._deserialize_aws_json_1_1(item)
        )
    return out


def _redact_sensitive(value: DestinationDescriptionList) -> list[Any]:
    import capo_firehose.types.destination_description

    return [
        capo_firehose.types.destination_description._redact_sensitive(item)
        for item in value
    ]
