"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeInstanceTypeLimitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.limits_by_role


class DescribeInstanceTypeLimitsResponse(TypedDict, closed=True):
    limits_by_role: NotRequired["capo_opensearch.types.limits_by_role.LimitsByRole"]
    """<p>Map that contains all applicable instance type limits.<code>data</code> refers to data nodes.<code>master</code> refers to dedicated master nodes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInstanceTypeLimitsResponse:
    out: DescribeInstanceTypeLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LimitsByRole") is not None:
        import capo_opensearch.types.limits_by_role

        out["limits_by_role"] = capo_opensearch.types.limits_by_role._deserialize_json(
            data["LimitsByRole"]
        )
    return out
