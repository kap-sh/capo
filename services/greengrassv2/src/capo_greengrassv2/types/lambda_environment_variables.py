"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaEnvironmentVariables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.non_empty_string
    import capo_greengrassv2.types.string

LambdaEnvironmentVariables: TypeAlias = dict[
    "capo_greengrassv2.types.non_empty_string.NonEmptyString",
    "capo_greengrassv2.types.string.String",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: LambdaEnvironmentVariables) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
