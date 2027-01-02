"""Generated from Smithy shape ``com.amazonaws.lakeformation#DescribeResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.resource_info


class DescribeResourceResponse(TypedDict, closed=True):
    resource_info: NotRequired["capo_lakeformation.types.resource_info.ResourceInfo"]
    """<p>A structure containing information about an Lake Formation resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeResourceResponse:
    out: DescribeResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceInfo") is not None:
        import capo_lakeformation.types.resource_info

        out["resource_info"] = capo_lakeformation.types.resource_info._deserialize_json(
            data["ResourceInfo"]
        )
    return out
