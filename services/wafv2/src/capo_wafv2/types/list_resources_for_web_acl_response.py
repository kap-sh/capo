"""Generated from Smithy shape ``com.amazonaws.wafv2#ListResourcesForWebACLResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.resource_arns


class ListResourcesForWebACLResponse(TypedDict, closed=True):
    resource_arns: NotRequired["capo_wafv2.types.resource_arns.ResourceArns"]
    """<p>The array of Amazon Resource Names (ARNs) of the associated resources.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResourcesForWebACLResponse:
    out: ListResourcesForWebACLResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArns") is not None:
        import capo_wafv2.types.resource_arns

        out["resource_arns"] = capo_wafv2.types.resource_arns._deserialize_aws_json_1_1(
            data["ResourceArns"]
        )
    return out
