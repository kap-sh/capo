"""Generated from Smithy shape ``com.amazonaws.lightsail#ResetDistributionCacheResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.operation
    import capo_lightsail.types.string


class ResetDistributionCacheResult(TypedDict, closed=True):
    status: NotRequired["capo_lightsail.types.string.string"]
    """<p>The status of the reset cache request.</p>"""
    create_time: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp of the reset cache request (<code>1479734909.17</code>) in Unix time format.</p>"""
    operation: NotRequired["capo_lightsail.types.operation.Operation"]
    """<p>An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResetDistributionCacheResult:
    out: ResetDistributionCacheResult = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("createTime") is not None:
        import capo_lightsail.types.iso_date

        out["create_time"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createTime"]
        )
    if data.get("operation") is not None:
        import capo_lightsail.types.operation

        out["operation"] = capo_lightsail.types.operation._deserialize_aws_json_1_1(
            data["operation"]
        )
    return out
