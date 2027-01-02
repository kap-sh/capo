"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#EvaluationErrorList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.evaluation_error_item

EvaluationErrorList: TypeAlias = list[
    "capo_verifiedpermissions.types.evaluation_error_item.EvaluationErrorItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EvaluationErrorList:
    import capo_verifiedpermissions.types.evaluation_error_item

    out: EvaluationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_verifiedpermissions.types.evaluation_error_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: EvaluationErrorList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
