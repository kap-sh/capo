"""Generated from Smithy shape ``com.amazonaws.cloudextensions#AwsServiceCapability``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.map_service_to_operation_list


class AwsServiceCapability(TypedDict, closed=True):
    services: "capo_cloudextensions.types.map_service_to_operation_list.MapServiceToOperationList"
    """A map of AWS service names to the list of API operations the extension is allowed to invoke."""


# --- restJson1 ser/de ---
def serialize_json(value: AwsServiceCapability) -> dict:
    out: dict = {}
    import capo_cloudextensions.types.map_service_to_operation_list

    out["services"] = (
        capo_cloudextensions.types.map_service_to_operation_list.serialize_json(
            value["services"]
        )
    )
    return out


def deserialize_json(data: dict) -> AwsServiceCapability:
    out: AwsServiceCapability = {}  # type: ignore[typeddict-item]
    if data.get("services") is not None:
        import capo_cloudextensions.types.map_service_to_operation_list

        out["services"] = (
            capo_cloudextensions.types.map_service_to_operation_list.deserialize_json(
                data["services"]
            )
        )
    else:
        out["services"] = {}
    return out
