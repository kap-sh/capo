"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ProcessingInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError, SerializationError
from capo_iotsitewise.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iotsitewise.types.dataset_item
    import capo_iotsitewise.types.timeseries_list


class ProcessingInputTimeseriesMember(TypedDict, closed=True):
    timeseries: "capo_iotsitewise.types.timeseries_list.TimeseriesList"


class ProcessingInputDatasetMember(TypedDict, closed=True):
    dataset: "capo_iotsitewise.types.dataset_item.DatasetItem"


ProcessingInput: TypeAlias = (
    ProcessingInputTimeseriesMember | ProcessingInputDatasetMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProcessingInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProcessingInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "timeseries" in value:
        import capo_iotsitewise.types.timeseries_list

        return {
            "timeseries": capo_iotsitewise.types.timeseries_list._serialize_json(
                value["timeseries"]
            )
        }
    elif "dataset" in value:
        import capo_iotsitewise.types.dataset_item

        return {
            "dataset": capo_iotsitewise.types.dataset_item._serialize_json(
                value["dataset"]
            )
        }
    else:
        raise SerializationError("ProcessingInput: no variant present")


def _deserialize_json(data: dict) -> ProcessingInput:
    if data.get("timeseries") is not None:
        import capo_iotsitewise.types.timeseries_list

        return {
            "timeseries": capo_iotsitewise.types.timeseries_list._deserialize_json(
                data["timeseries"]
            )
        }
    elif data.get("dataset") is not None:
        import capo_iotsitewise.types.dataset_item

        return {
            "dataset": capo_iotsitewise.types.dataset_item._deserialize_json(
                data["dataset"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ProcessingInput: no recognized variant key")
