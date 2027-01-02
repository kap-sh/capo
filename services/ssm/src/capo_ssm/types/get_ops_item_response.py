"""Generated from Smithy shape ``com.amazonaws.ssm#GetOpsItemResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_item


class GetOpsItemResponse(TypedDict, closed=True):
    ops_item: NotRequired["capo_ssm.types.ops_item.OpsItem"]
    """<p>The OpsItem.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetOpsItemResponse:
    out: GetOpsItemResponse = {}  # type: ignore[typeddict-item]
    if data.get("OpsItem") is not None:
        import capo_ssm.types.ops_item

        out["ops_item"] = capo_ssm.types.ops_item._deserialize_aws_json_1_1(
            data["OpsItem"]
        )
    return out
