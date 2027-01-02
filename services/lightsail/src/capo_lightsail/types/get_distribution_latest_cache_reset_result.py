"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDistributionLatestCacheResetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.string


class GetDistributionLatestCacheResetResult(TypedDict, closed=True):
    status: NotRequired["capo_lightsail.types.string.string"]
    """<p>The status of the last cache reset.</p>"""
    create_time: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp of the last cache reset (<code>1479734909.17</code>) in Unix time format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDistributionLatestCacheResetResult:
    out: GetDistributionLatestCacheResetResult = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("createTime") is not None:
        import capo_lightsail.types.iso_date

        out["create_time"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createTime"]
        )
    return out
