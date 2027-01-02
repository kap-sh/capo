"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateAnswerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.answer
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.workload_id


class UpdateAnswerOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    answer: NotRequired["capo_wellarchitected.types.answer.Answer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAnswerOutput:
    out: UpdateAnswerOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("Answer") is not None:
        import capo_wellarchitected.types.answer

        out["answer"] = capo_wellarchitected.types.answer._deserialize_json(
            data["Answer"]
        )
    return out
