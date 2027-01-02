"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseSnapshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_snapshot


class GetRelationalDatabaseSnapshotResult(TypedDict, closed=True):
    relational_database_snapshot: NotRequired[
        "capo_lightsail.types.relational_database_snapshot.RelationalDatabaseSnapshot"
    ]
    """<p>An object describing the specified database snapshot.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseSnapshotResult:
    out: GetRelationalDatabaseSnapshotResult = {}  # type: ignore[typeddict-item]
    if data.get("relationalDatabaseSnapshot") is not None:
        import capo_lightsail.types.relational_database_snapshot

        out["relational_database_snapshot"] = (
            capo_lightsail.types.relational_database_snapshot._deserialize_aws_json_1_1(
                data["relationalDatabaseSnapshot"]
            )
        )
    return out
