"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaEventSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.lambda_event_source

LambdaEventSourceList: TypeAlias = list[
    "capo_greengrassv2.types.lambda_event_source.LambdaEventSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaEventSourceList) -> list:
    import capo_greengrassv2.types.lambda_event_source

    out: list = []
    for item in value:
        out.append(capo_greengrassv2.types.lambda_event_source._serialize_json(item))
    return out
