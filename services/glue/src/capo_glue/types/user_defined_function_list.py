"""Generated from Smithy shape ``com.amazonaws.glue#UserDefinedFunctionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.user_defined_function

UserDefinedFunctionList: TypeAlias = list[
    "capo_glue.types.user_defined_function.UserDefinedFunction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserDefinedFunctionList:
    import capo_glue.types.user_defined_function

    out: UserDefinedFunctionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.user_defined_function._deserialize_aws_json_1_1(item)
        )
    return out
