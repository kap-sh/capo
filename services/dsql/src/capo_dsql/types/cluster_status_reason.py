"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterStatusReason``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_status_reason_code


class ClusterStatusReason(TypedDict, closed=True):
    error: "capo_dsql.types.cluster_status_reason_code.ClusterStatusReasonCode"
    """<p>The reason code. For what each code means, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/point-in-time-recovery.html#pitr-restore-failures">Troubleshooting point-in-time restore failures</a> in the <i>Aurora DSQL User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ClusterStatusReason) -> dict:
    out: dict = {}
    import capo_dsql.types.cluster_status_reason_code

    out["error"] = capo_dsql.types.cluster_status_reason_code.serialize_json(
        value["error"]
    )
    return out


def deserialize_json(data: dict) -> ClusterStatusReason:
    out: ClusterStatusReason = {}  # type: ignore[typeddict-item]
    if data.get("error") is not None:
        import capo_dsql.types.cluster_status_reason_code

        out["error"] = capo_dsql.types.cluster_status_reason_code.deserialize_json(
            data["error"]
        )
    else:
        import typing

        out["error"] = typing.cast(
            "capo_dsql.types.cluster_status_reason_code.ClusterStatusReasonCode", ""
        )
    return out
