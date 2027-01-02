"""Generated from Smithy shape ``com.amazonaws.fsx#Snapshots``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot

Snapshots: TypeAlias = list["capo_fsx.types.snapshot.Snapshot"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Snapshots:
    import capo_fsx.types.snapshot

    out: Snapshots = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.snapshot._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Snapshots) -> list[Any]:
    import capo_fsx.types.snapshot

    return [capo_fsx.types.snapshot._redact_sensitive(item) for item in value]
