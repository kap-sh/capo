"""Generated from Smithy shape ``com.amazonaws.s3vectors#TargetObjectKeyFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3vectors.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3vectors.types.partitioned_prefix


class TargetObjectKeyFormat(TypedDict, closed=True):
    partitioned_prefix: "capo_s3vectors.types.partitioned_prefix.PartitionedPrefix"
    """<p>Partitions log object keys by date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TargetObjectKeyFormat) -> dict:
    out: dict = {}
    import capo_s3vectors.types.partitioned_prefix

    out["partitionedPrefix"] = capo_s3vectors.types.partitioned_prefix._serialize_json(
        value["partitioned_prefix"]
    )
    return out


def _deserialize_json(data: dict) -> TargetObjectKeyFormat:
    out: TargetObjectKeyFormat = {}  # type: ignore[typeddict-item]
    if data.get("partitionedPrefix") is not None:
        import capo_s3vectors.types.partitioned_prefix

        out["partitioned_prefix"] = (
            capo_s3vectors.types.partitioned_prefix._deserialize_json(
                data["partitionedPrefix"]
            )
        )
    else:
        raise DeserializationError("TargetObjectKeyFormat.partitioned_prefix required")
    return out
