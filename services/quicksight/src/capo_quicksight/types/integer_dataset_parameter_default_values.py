"""Generated from Smithy shape ``com.amazonaws.quicksight#IntegerDatasetParameterDefaultValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.integer_dataset_parameter_value_list


class IntegerDatasetParameterDefaultValues(TypedDict, closed=True):
    static_values: NotRequired[
        "capo_quicksight.types.integer_dataset_parameter_value_list.IntegerDatasetParameterValueList"
    ]
    """<p>A list of static default values for a given integer parameter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntegerDatasetParameterDefaultValues) -> dict:
    out: dict = {}
    if "static_values" in value:
        import capo_quicksight.types.integer_dataset_parameter_value_list

        out["StaticValues"] = (
            capo_quicksight.types.integer_dataset_parameter_value_list._serialize_json(
                value["static_values"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IntegerDatasetParameterDefaultValues:
    out: IntegerDatasetParameterDefaultValues = {}  # type: ignore[typeddict-item]
    if data.get("StaticValues") is not None:
        import capo_quicksight.types.integer_dataset_parameter_value_list

        out["static_values"] = (
            capo_quicksight.types.integer_dataset_parameter_value_list._deserialize_json(
                data["StaticValues"]
            )
        )
    return out
