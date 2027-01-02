"""Generated from Smithy shape ``com.amazonaws.forecast#Schema``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.schema_attributes


class Schema(TypedDict, closed=True):
    attributes: NotRequired["capo_forecast.types.schema_attributes.SchemaAttributes"]
    """<p>An array of attributes specifying the name and type of each field in a dataset.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Schema) -> dict:
    out: dict = {}
    if "attributes" in value:
        import capo_forecast.types.schema_attributes

        out["Attributes"] = (
            capo_forecast.types.schema_attributes._serialize_aws_json_1_1(
                value["attributes"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Schema:
    out: Schema = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_forecast.types.schema_attributes

        out["attributes"] = (
            capo_forecast.types.schema_attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    return out
