"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#RecoveryPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_redshift_serverless.types.namespace_name
    import capo_redshift_serverless.types.workgroup_name


class RecoveryPoint(TypedDict, closed=True):
    recovery_point_id: NotRequired["str"]
    """<p>The unique identifier of the recovery point.</p>"""
    recovery_point_create_time: NotRequired["datetime.datetime"]
    """<p>The time the recovery point is created.</p>"""
    total_size_in_mega_bytes: NotRequired["float"]
    """<p>The total size of the data in the recovery point in megabytes.</p>"""
    namespace_name: NotRequired[
        "capo_redshift_serverless.types.namespace_name.NamespaceName"
    ]
    """<p>The name of the namespace the recovery point is associated with.</p>"""
    workgroup_name: NotRequired[
        "capo_redshift_serverless.types.workgroup_name.WorkgroupName"
    ]
    """<p>The name of the workgroup the recovery point is associated with.</p>"""
    namespace_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the namespace the recovery point is associated with.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecoveryPoint:
    out: RecoveryPoint = {}  # type: ignore[typeddict-item]
    if data.get("recoveryPointId") is not None:
        out["recovery_point_id"] = data["recoveryPointId"]
    if data.get("recoveryPointCreateTime") is not None:
        import datetime

        out["recovery_point_create_time"] = datetime.datetime.fromisoformat(
            data["recoveryPointCreateTime"].replace("Z", "+00:00")
        )
    if data.get("totalSizeInMegaBytes") is not None:
        out["total_size_in_mega_bytes"] = float(data["totalSizeInMegaBytes"])
    if data.get("namespaceName") is not None:
        out["namespace_name"] = data["namespaceName"]
    if data.get("workgroupName") is not None:
        out["workgroup_name"] = data["workgroupName"]
    if data.get("namespaceArn") is not None:
        out["namespace_arn"] = data["namespaceArn"]
    return out
