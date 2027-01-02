"""Generated from Smithy shape ``com.amazonaws.connect#UseCase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.use_case_id
    import capo_connect.types.use_case_type


class UseCase(TypedDict, closed=True):
    use_case_id: NotRequired["capo_connect.types.use_case_id.UseCaseId"]
    """<p>The identifier for the use case.</p>"""
    use_case_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the use case.</p>"""
    use_case_type: NotRequired["capo_connect.types.use_case_type.UseCaseType"]
    """<p>The type of use case to associate to the integration association. Each integration association can have only one of each use case type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UseCase:
    out: UseCase = {}  # type: ignore[typeddict-item]
    if data.get("UseCaseId") is not None:
        out["use_case_id"] = data["UseCaseId"]
    if data.get("UseCaseArn") is not None:
        out["use_case_arn"] = data["UseCaseArn"]
    if data.get("UseCaseType") is not None:
        import capo_connect.types.use_case_type

        out["use_case_type"] = capo_connect.types.use_case_type._deserialize_json(
            data["UseCaseType"]
        )
    return out
