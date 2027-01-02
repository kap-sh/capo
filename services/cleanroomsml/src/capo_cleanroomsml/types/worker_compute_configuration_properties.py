"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#WorkerComputeConfigurationProperties``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanroomsml.errors import DeserializationError, SerializationError
from capo_cleanroomsml.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanroomsml.types.spark_properties


class WorkerComputeConfigurationPropertiesSparkMember(TypedDict, closed=True):
    spark: "capo_cleanroomsml.types.spark_properties.SparkProperties"


WorkerComputeConfigurationProperties: TypeAlias = (
    WorkerComputeConfigurationPropertiesSparkMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: WorkerComputeConfigurationProperties) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WorkerComputeConfigurationProperties: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "spark" in value:
        import capo_cleanroomsml.types.spark_properties

        return {
            "spark": capo_cleanroomsml.types.spark_properties._serialize_json(
                value["spark"]
            )
        }
    else:
        raise SerializationError(
            "WorkerComputeConfigurationProperties: no variant present"
        )


def _deserialize_json(data: dict) -> WorkerComputeConfigurationProperties:
    if data.get("spark") is not None:
        import capo_cleanroomsml.types.spark_properties

        return {
            "spark": capo_cleanroomsml.types.spark_properties._deserialize_json(
                data["spark"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "WorkerComputeConfigurationProperties: no recognized variant key"
        )
