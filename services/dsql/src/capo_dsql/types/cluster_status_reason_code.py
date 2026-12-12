"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason that a cluster is in its current status. New codes might be added. The following codes are available:</p> <dl> <dt>SOURCE_CMK_INACCESSIBLE</dt> <dd> <p>Aurora DSQL can't access the AWS Key Management Service (AWS KMS) key that encrypts the source cluster.</p> </dd> <dt>CLUSTER_CMK_INACCESSIBLE</dt> <dd> <p>Aurora DSQL can't access the AWS KMS key that you specified for the new cluster.</p> </dd> <dt>REMOTE_CLUSTER_SOURCE_CMK_INACCESSIBLE</dt> <dd> <p>In a multi-Region cluster, Aurora DSQL can't access the AWS KMS key that encrypts a peer cluster's source cluster.</p> </dd> <dt>REMOTE_CLUSTER_CMK_INACCESSIBLE</dt> <dd> <p>In a multi-Region cluster, Aurora DSQL can't access the AWS KMS key that encrypts a peer cluster.</p> </dd> <dt>SOURCE_TIME_OUT_OF_RANGE</dt> <dd> <p>The point in time is outside the source cluster's recovery window.</p> </dd> <dt>REMOTE_CLUSTER_SOURCE_TIME_OUT_OF_RANGE</dt> <dd> <p>In a multi-Region cluster, the point in time is outside the recovery window of a peer cluster's source cluster.</p> </dd> <dt>REMOTE_SOURCE_CLUSTER_ID_MISMATCH</dt> <dd> <p>In a multi-Region cluster, the peer clusters were created from source clusters that aren't peers of each other.</p> </dd> <dt>REMOTE_SOURCE_TIME_MISMATCH</dt> <dd> <p>In a multi-Region cluster, the peer clusters were created from different points in time.</p> </dd> <dt>REMOTE_SOURCE_PRESENCE_MISMATCH</dt> <dd> <p>In a multi-Region cluster, some peer clusters were created from a source and others weren't.</p> </dd> <dt>INTERNAL_ERROR</dt> <dd> <p>An internal error occurred.</p> </dd> </dl>"""
ClusterStatusReasonCode: TypeAlias = Literal[
    "SOURCE_CMK_INACCESSIBLE",
    "CLUSTER_CMK_INACCESSIBLE",
    "REMOTE_CLUSTER_SOURCE_CMK_INACCESSIBLE",
    "REMOTE_CLUSTER_CMK_INACCESSIBLE",
    "SOURCE_TIME_OUT_OF_RANGE",
    "REMOTE_CLUSTER_SOURCE_TIME_OUT_OF_RANGE",
    "REMOTE_SOURCE_CLUSTER_ID_MISMATCH",
    "REMOTE_SOURCE_TIME_MISMATCH",
    "REMOTE_SOURCE_PRESENCE_MISMATCH",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: ClusterStatusReasonCode) -> str:
    return value


def deserialize_json(data: str) -> ClusterStatusReasonCode:
    return cast(ClusterStatusReasonCode, data)
