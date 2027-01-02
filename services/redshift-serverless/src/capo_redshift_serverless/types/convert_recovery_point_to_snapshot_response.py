"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ConvertRecoveryPointToSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.snapshot


class ConvertRecoveryPointToSnapshotResponse(TypedDict, closed=True):
    snapshot: NotRequired["capo_redshift_serverless.types.snapshot.Snapshot"]
    """<p>The snapshot converted from the recovery point.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConvertRecoveryPointToSnapshotResponse:
    out: ConvertRecoveryPointToSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("snapshot") is not None:
        import capo_redshift_serverless.types.snapshot

        out["snapshot"] = (
            capo_redshift_serverless.types.snapshot._deserialize_aws_json_1_1(
                data["snapshot"]
            )
        )
    return out
