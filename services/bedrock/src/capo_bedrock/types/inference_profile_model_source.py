"""Generated from Smithy shape ``com.amazonaws.bedrock#InferenceProfileModelSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.inference_profile_model_source_arn


class InferenceProfileModelSourceCopyFromMember(TypedDict, closed=True):
    copyFrom: "capo_bedrock.types.inference_profile_model_source_arn.InferenceProfileModelSourceArn"


InferenceProfileModelSource: TypeAlias = (
    InferenceProfileModelSourceCopyFromMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: InferenceProfileModelSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InferenceProfileModelSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "copyFrom" in value:
        return {"copyFrom": value["copyFrom"]}
    else:
        raise SerializationError("InferenceProfileModelSource: no variant present")
