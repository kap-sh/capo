"""Generated from Smithy shape ``com.amazonaws.dsql#EphemeralDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime


class EphemeralDetails(TypedDict, closed=True):
    cluster_will_be_deleted_at: "datetime.datetime"
    """<p>The time when Aurora DSQL deletes the cluster automatically.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EphemeralDetails) -> dict:
    out: dict = {}
    import capo_dsql.types._prelude.timestamp

    out["clusterWillBeDeletedAt"] = capo_dsql.types._prelude.timestamp.serialize_json(
        value["cluster_will_be_deleted_at"]
    )
    return out


def deserialize_json(data: dict) -> EphemeralDetails:
    out: EphemeralDetails = {}  # type: ignore[typeddict-item]
    if data.get("clusterWillBeDeletedAt") is not None:
        import capo_dsql.types._prelude.timestamp

        out["cluster_will_be_deleted_at"] = (
            capo_dsql.types._prelude.timestamp.deserialize_json(
                data["clusterWillBeDeletedAt"]
            )
        )
    else:
        import datetime

        out["cluster_will_be_deleted_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
