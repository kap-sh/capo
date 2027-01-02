"""Generated from Smithy shape ``com.amazonaws.quicksight#DecimalParameterDeclaration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.decimal_default_values
    import capo_quicksight.types.decimal_value_when_unset_configuration
    import capo_quicksight.types.mapped_data_set_parameters
    import capo_quicksight.types.parameter_name
    import capo_quicksight.types.parameter_value_type


class DecimalParameterDeclaration(TypedDict, closed=True):
    parameter_value_type: (
        "capo_quicksight.types.parameter_value_type.ParameterValueType"
    )
    """<p>The value type determines whether the parameter is a single-value or multi-value parameter.</p>"""
    name: "capo_quicksight.types.parameter_name.ParameterName"
    """<p>The name of the parameter that is being declared.</p>"""
    default_values: NotRequired[
        "capo_quicksight.types.decimal_default_values.DecimalDefaultValues"
    ]
    """<p>The default values of a parameter. If the parameter is a single-value parameter, a maximum of one default value can be provided.</p>"""
    value_when_unset: NotRequired[
        "capo_quicksight.types.decimal_value_when_unset_configuration.DecimalValueWhenUnsetConfiguration"
    ]
    """<p>The configuration that defines the default value of a <code>Decimal</code> parameter when a value has not been set.</p>"""
    mapped_data_set_parameters: NotRequired[
        "capo_quicksight.types.mapped_data_set_parameters.MappedDataSetParameters"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: DecimalParameterDeclaration) -> dict:
    out: dict = {}
    import capo_quicksight.types.parameter_value_type

    out["ParameterValueType"] = (
        capo_quicksight.types.parameter_value_type._serialize_json(
            value["parameter_value_type"]
        )
    )
    out["Name"] = value["name"]
    if "default_values" in value:
        import capo_quicksight.types.decimal_default_values

        out["DefaultValues"] = (
            capo_quicksight.types.decimal_default_values._serialize_json(
                value["default_values"]
            )
        )
    if "value_when_unset" in value:
        import capo_quicksight.types.decimal_value_when_unset_configuration

        out["ValueWhenUnset"] = (
            capo_quicksight.types.decimal_value_when_unset_configuration._serialize_json(
                value["value_when_unset"]
            )
        )
    if "mapped_data_set_parameters" in value:
        import capo_quicksight.types.mapped_data_set_parameters

        out["MappedDataSetParameters"] = (
            capo_quicksight.types.mapped_data_set_parameters._serialize_json(
                value["mapped_data_set_parameters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DecimalParameterDeclaration:
    out: DecimalParameterDeclaration = {}  # type: ignore[typeddict-item]
    if data.get("ParameterValueType") is not None:
        import capo_quicksight.types.parameter_value_type

        out["parameter_value_type"] = (
            capo_quicksight.types.parameter_value_type._deserialize_json(
                data["ParameterValueType"]
            )
        )
    else:
        import typing

        out["parameter_value_type"] = typing.cast(
            "capo_quicksight.types.parameter_value_type.ParameterValueType", ""
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("DefaultValues") is not None:
        import capo_quicksight.types.decimal_default_values

        out["default_values"] = (
            capo_quicksight.types.decimal_default_values._deserialize_json(
                data["DefaultValues"]
            )
        )
    if data.get("ValueWhenUnset") is not None:
        import capo_quicksight.types.decimal_value_when_unset_configuration

        out["value_when_unset"] = (
            capo_quicksight.types.decimal_value_when_unset_configuration._deserialize_json(
                data["ValueWhenUnset"]
            )
        )
    if data.get("MappedDataSetParameters") is not None:
        import capo_quicksight.types.mapped_data_set_parameters

        out["mapped_data_set_parameters"] = (
            capo_quicksight.types.mapped_data_set_parameters._deserialize_json(
                data["MappedDataSetParameters"]
            )
        )
    return out


def _redact_sensitive(value: DecimalParameterDeclaration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "default_values" in value:
        import capo_quicksight.types.decimal_default_values

        out["default_values"] = (
            capo_quicksight.types.decimal_default_values._redact_sensitive(
                value["default_values"]
            )
        )
    if "value_when_unset" in value:
        import capo_quicksight.types.decimal_value_when_unset_configuration

        out["value_when_unset"] = (
            capo_quicksight.types.decimal_value_when_unset_configuration._redact_sensitive(
                value["value_when_unset"]
            )
        )
    return out
