"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingProjection``."""

from typing_extensions import TypedDict


class SizingProjection(TypedDict, closed=True):
    year: "int"
    """The year of the projection period that this projection describes, numbered from 1 to the value of `ProjectionYears`."""
    required_node_count: "int"
    """The recommended number of appliance nodes for the projection year."""
    data_storage_size_ti_b_per_node: "float"
    """The recommended data storage capacity per node, in tebibytes (TiB)."""
    metadata_storage_size_ti_b_per_node: "float"
    """The recommended metadata storage capacity per node, in tebibytes (TiB)."""


# --- restJson1 ser/de ---
def serialize_json(value: SizingProjection) -> dict:
    out: dict = {}
    out["Year"] = value["year"]
    out["RequiredNodeCount"] = value["required_node_count"]
    out["DataStorageSizeTiBPerNode"] = (
        "NaN"
        if value["data_storage_size_ti_b_per_node"]
        != value["data_storage_size_ti_b_per_node"]
        else "Infinity"
        if value["data_storage_size_ti_b_per_node"] == float("inf")
        else "-Infinity"
        if value["data_storage_size_ti_b_per_node"] == float("-inf")
        else value["data_storage_size_ti_b_per_node"]
    )
    out["MetadataStorageSizeTiBPerNode"] = (
        "NaN"
        if value["metadata_storage_size_ti_b_per_node"]
        != value["metadata_storage_size_ti_b_per_node"]
        else "Infinity"
        if value["metadata_storage_size_ti_b_per_node"] == float("inf")
        else "-Infinity"
        if value["metadata_storage_size_ti_b_per_node"] == float("-inf")
        else value["metadata_storage_size_ti_b_per_node"]
    )
    return out


def deserialize_json(data: dict) -> SizingProjection:
    out: SizingProjection = {}  # type: ignore[typeddict-item]
    if data.get("Year") is not None:
        out["year"] = data["Year"]
    else:
        out["year"] = 0
    if data.get("RequiredNodeCount") is not None:
        out["required_node_count"] = data["RequiredNodeCount"]
    else:
        out["required_node_count"] = 0
    if data.get("DataStorageSizeTiBPerNode") is not None:
        out["data_storage_size_ti_b_per_node"] = float(
            data["DataStorageSizeTiBPerNode"]
        )
    else:
        out["data_storage_size_ti_b_per_node"] = 0.0
    if data.get("MetadataStorageSizeTiBPerNode") is not None:
        out["metadata_storage_size_ti_b_per_node"] = float(
            data["MetadataStorageSizeTiBPerNode"]
        )
    else:
        out["metadata_storage_size_ti_b_per_node"] = 0.0
    return out
