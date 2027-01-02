"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ProblemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.problem

ProblemList: TypeAlias = list["capo_application_insights.types.problem.Problem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProblemList:
    import capo_application_insights.types.problem

    out: ProblemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.problem._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProblemList:
    import capo_application_insights.types.problem

    out: ProblemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_insights.types.problem._deserialize_cbor(item))
    return out
