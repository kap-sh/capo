"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityParameterDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.description
    import capo_coda.types.parameter_name
    import capo_coda.types.parameter_source
    import capo_coda.types.parameter_type


class CapabilityParameterDefinition(TypedDict, closed=True):
    name: "capo_coda.types.parameter_name.ParameterName"
    """<p>The name of the parameter.</p>"""
    type: "capo_coda.types.parameter_type.ParameterType"
    """<p>The data type of the parameter's value.</p>"""
    description: "capo_coda.types.description.Description"
    """<p>A description of the parameter.</p>"""
    is_required: "bool"
    """<p>Specifies whether a value for the parameter is required.</p>"""
    source: "capo_coda.types.parameter_source.ParameterSource"
    """<p>The source of the parameter's value.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CapabilityParameterDefinition) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_coda.types.parameter_type

    out["Type"] = capo_coda.types.parameter_type._serialize_aws_json_1_0(value["type"])
    out["Description"] = value["description"]
    out["IsRequired"] = value["is_required"]
    import capo_coda.types.parameter_source

    out["Source"] = capo_coda.types.parameter_source._serialize_aws_json_1_0(
        value["source"]
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> CapabilityParameterDefinition:
    out: CapabilityParameterDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Type") is not None:
        import capo_coda.types.parameter_type

        out["type"] = capo_coda.types.parameter_type._deserialize_aws_json_1_0(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast("capo_coda.types.parameter_type.ParameterType", "")
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    else:
        out["description"] = ""
    if data.get("IsRequired") is not None:
        out["is_required"] = data["IsRequired"]
    else:
        out["is_required"] = False
    if data.get("Source") is not None:
        import capo_coda.types.parameter_source

        out["source"] = capo_coda.types.parameter_source._deserialize_aws_json_1_0(
            data["Source"]
        )
    else:
        import typing

        out["source"] = typing.cast(
            "capo_coda.types.parameter_source.ParameterSource", ""
        )
    return out
