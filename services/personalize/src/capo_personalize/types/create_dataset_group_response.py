"""Generated from Smithy shape ``com.amazonaws.personalize#CreateDatasetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.domain


class CreateDatasetGroupResponse(TypedDict, closed=True):
    dataset_group_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the new dataset group.</p>"""
    domain: NotRequired["capo_personalize.types.domain.Domain"]
    """<p>The domain for the new Domain dataset group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDatasetGroupResponse:
    out: CreateDatasetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetGroupArn") is not None:
        out["dataset_group_arn"] = data["datasetGroupArn"]
    if data.get("domain") is not None:
        import capo_personalize.types.domain

        out["domain"] = capo_personalize.types.domain._deserialize_aws_json_1_1(
            data["domain"]
        )
    return out
