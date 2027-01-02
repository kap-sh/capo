"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#Record``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.date
    import capo_keyspacesstreams.types.keyspaces_keys_map
    import capo_keyspacesstreams.types.keyspaces_row
    import capo_keyspacesstreams.types.origin_type
    import capo_keyspacesstreams.types.sequence_number


class Record(TypedDict, closed=True):
    event_version: NotRequired["str"]
    """<p>The version of the record format, used to track the evolution of the record structure over time.</p>"""
    created_at: NotRequired["capo_keyspacesstreams.types.date.Date"]
    """<p>The timestamp indicating when this change data capture record was created.</p>"""
    origin: NotRequired["capo_keyspacesstreams.types.origin_type.OriginType"]
    """<p>The origin or source of this change data capture record.</p>"""
    partition_keys: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_keys_map.KeyspacesKeysMap"
    ]
    """<p>The partition key columns and their values for the affected row.</p>"""
    clustering_keys: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_keys_map.KeyspacesKeysMap"
    ]
    """<p>The clustering key columns and their values for the affected row, which determine the order of rows within a partition.</p>"""
    new_image: NotRequired["capo_keyspacesstreams.types.keyspaces_row.KeyspacesRow"]
    """<p>The state of the row after the change operation that generated this record.</p>"""
    old_image: NotRequired["capo_keyspacesstreams.types.keyspaces_row.KeyspacesRow"]
    """<p>The state of the row before the change operation that generated this record.</p>"""
    sequence_number: NotRequired[
        "capo_keyspacesstreams.types.sequence_number.SequenceNumber"
    ]
    """<p>A unique identifier assigned to this record within the shard, used for ordering and tracking purposes.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Record:
    out: Record = {}  # type: ignore[typeddict-item]
    if data.get("eventVersion") is not None:
        out["event_version"] = data["eventVersion"]
    if data.get("createdAt") is not None:
        import capo_keyspacesstreams.types.date

        out["created_at"] = capo_keyspacesstreams.types.date._deserialize_aws_json_1_0(
            data["createdAt"]
        )
    if data.get("origin") is not None:
        import capo_keyspacesstreams.types.origin_type

        out["origin"] = (
            capo_keyspacesstreams.types.origin_type._deserialize_aws_json_1_0(
                data["origin"]
            )
        )
    if data.get("partitionKeys") is not None:
        import capo_keyspacesstreams.types.keyspaces_keys_map

        out["partition_keys"] = (
            capo_keyspacesstreams.types.keyspaces_keys_map._deserialize_aws_json_1_0(
                data["partitionKeys"]
            )
        )
    if data.get("clusteringKeys") is not None:
        import capo_keyspacesstreams.types.keyspaces_keys_map

        out["clustering_keys"] = (
            capo_keyspacesstreams.types.keyspaces_keys_map._deserialize_aws_json_1_0(
                data["clusteringKeys"]
            )
        )
    if data.get("newImage") is not None:
        import capo_keyspacesstreams.types.keyspaces_row

        out["new_image"] = (
            capo_keyspacesstreams.types.keyspaces_row._deserialize_aws_json_1_0(
                data["newImage"]
            )
        )
    if data.get("oldImage") is not None:
        import capo_keyspacesstreams.types.keyspaces_row

        out["old_image"] = (
            capo_keyspacesstreams.types.keyspaces_row._deserialize_aws_json_1_0(
                data["oldImage"]
            )
        )
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    return out
