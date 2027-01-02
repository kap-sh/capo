"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunDataset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.dataset_source_type


class ExperimentRunDataset(TypedDict, closed=True):
    source: "capo_cloudwatchomni.types.dataset_source_type.DatasetSourceType"
    """Where the dataset comes from."""
    id: NotRequired["str"]
    """The ID of the dataset, from 1 to 256 characters. Required for AGENTCORE datasets. FILE and OTHER datasets require an id or a name (DATASET_ID_REQUIRED)."""
    name: NotRequired["str"]
    """The name of the dataset, from 1 to 256 characters. FILE and OTHER datasets require an id or a name."""
    version: NotRequired["str"]
    """The version of the dataset. For AGENTCORE datasets, a published version number. Required for hosted runs (FIELD_REQUIRED without it), and DRAFT is rejected. Optional and informational for reported runs."""
    case_count: NotRequired["int"]
    """The number of cases the run will report. Cases that are never reported count as not run. Output only for hosted runs."""
    content_hash: NotRequired["str"]
    """A SHA-256 hash of the dataset's content, in the form sha256:<64 hex digits>. Output only for hosted runs."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentRunDataset) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.dataset_source_type

    out["source"] = capo_cloudwatchomni.types.dataset_source_type._serialize_cbor(
        value["source"]
    )
    if "id" in value:
        out["id"] = value["id"]
    if "name" in value:
        out["name"] = value["name"]
    if "version" in value:
        out["version"] = value["version"]
    if "case_count" in value:
        out["caseCount"] = value["case_count"]
    if "content_hash" in value:
        out["contentHash"] = value["content_hash"]
    return out


def _deserialize_cbor(data: dict) -> ExperimentRunDataset:
    out: ExperimentRunDataset = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_cloudwatchomni.types.dataset_source_type

        out["source"] = capo_cloudwatchomni.types.dataset_source_type._deserialize_cbor(
            data["source"]
        )
    else:
        import typing

        out["source"] = typing.cast(
            "capo_cloudwatchomni.types.dataset_source_type.DatasetSourceType", ""
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("caseCount") is not None:
        out["case_count"] = data["caseCount"]
    if data.get("contentHash") is not None:
        out["content_hash"] = data["contentHash"]
    return out
