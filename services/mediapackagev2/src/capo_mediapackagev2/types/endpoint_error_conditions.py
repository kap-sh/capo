"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#EndpointErrorConditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.endpoint_error_condition

EndpointErrorConditions: TypeAlias = list[
    "capo_mediapackagev2.types.endpoint_error_condition.EndpointErrorCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointErrorConditions) -> list:
    import capo_mediapackagev2.types.endpoint_error_condition

    out: list = []
    for item in value:
        out.append(
            capo_mediapackagev2.types.endpoint_error_condition._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> EndpointErrorConditions:
    import capo_mediapackagev2.types.endpoint_error_condition

    out: EndpointErrorConditions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.endpoint_error_condition._deserialize_json(item)
        )
    return out
