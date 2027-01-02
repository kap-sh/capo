"""Generated from Smithy shape ``com.amazonaws.glue#ExtractedParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connector_property_key
    import capo_glue.types.default_value
    import capo_glue.types.property_location
    import capo_glue.types.response_extraction_mapping


class ExtractedParameter(TypedDict, closed=True):
    key: NotRequired["capo_glue.types.connector_property_key.ConnectorPropertyKey"]
    """<p>The parameter key name that will be used in subsequent requests.</p>"""
    default_value: NotRequired["capo_glue.types.default_value.DefaultValue"]
    """<p>The default value to use if the parameter cannot be extracted from the response.</p>"""
    property_location: NotRequired["capo_glue.types.property_location.PropertyLocation"]
    """<p>Specifies where this extracted parameter should be placed in subsequent requests, such as in headers, query parameters, or request body.</p>"""
    value: NotRequired[
        "capo_glue.types.response_extraction_mapping.ResponseExtractionMapping"
    ]
    """<p>The JSON path or extraction mapping that defines how to extract the parameter value from API responses.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtractedParameter) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "default_value" in value:
        out["DefaultValue"] = value["default_value"]
    if "property_location" in value:
        import capo_glue.types.property_location

        out["PropertyLocation"] = (
            capo_glue.types.property_location._serialize_aws_json_1_1(
                value["property_location"]
            )
        )
    if "value" in value:
        import capo_glue.types.response_extraction_mapping

        out["Value"] = (
            capo_glue.types.response_extraction_mapping._serialize_aws_json_1_1(
                value["value"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ExtractedParameter:
    out: ExtractedParameter = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    if data.get("PropertyLocation") is not None:
        import capo_glue.types.property_location

        out["property_location"] = (
            capo_glue.types.property_location._deserialize_aws_json_1_1(
                data["PropertyLocation"]
            )
        )
    if data.get("Value") is not None:
        import capo_glue.types.response_extraction_mapping

        out["value"] = (
            capo_glue.types.response_extraction_mapping._deserialize_aws_json_1_1(
                data["Value"]
            )
        )
    return out
