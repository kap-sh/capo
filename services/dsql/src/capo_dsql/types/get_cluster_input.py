"""Generated from Smithy shape ``com.amazonaws.dsql#GetClusterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_id
    import capo_dsql.types.include_deleted


class GetClusterInput(TypedDict, closed=True):
    identifier: "capo_dsql.types.cluster_id.ClusterId"
    """<p>The ID of the cluster to retrieve.</p>"""
    include_deleted: NotRequired["capo_dsql.types.include_deleted.IncludeDeleted"]
    """<p>Specifies whether to return a deleted cluster that you can still recover. If <code>true</code>, a deleted cluster is returned with the status <code>DELETED</code> until its <code>recoverableUntil</code> time. If you omit this parameter or specify <code>false</code>, a deleted cluster isn't found.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetClusterInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetClusterInput:
    out: GetClusterInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("includeDeleted") is not None:
        out["include_deleted"] = data["includeDeleted"]
    return out
