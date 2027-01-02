"""Generated from Smithy shape ``com.amazonaws.quicksight#SetParameterValueConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.destination_parameter_value_configuration
    import capo_quicksight.types.parameter_name


class SetParameterValueConfiguration(TypedDict, closed=True):
    destination_parameter_name: "capo_quicksight.types.parameter_name.ParameterName"
    """<p>The destination parameter name of the <code>SetParameterValueConfiguration</code>.</p>"""
    value: "capo_quicksight.types.destination_parameter_value_configuration.DestinationParameterValueConfiguration"


# --- restJson1 ser/de ---
def _serialize_json(value: SetParameterValueConfiguration) -> dict:
    out: dict = {}
    out["DestinationParameterName"] = value["destination_parameter_name"]
    import capo_quicksight.types.destination_parameter_value_configuration

    out["Value"] = (
        capo_quicksight.types.destination_parameter_value_configuration._serialize_json(
            value["value"]
        )
    )
    return out


def _deserialize_json(data: dict) -> SetParameterValueConfiguration:
    out: SetParameterValueConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DestinationParameterName") is not None:
        out["destination_parameter_name"] = data["DestinationParameterName"]
    else:
        out["destination_parameter_name"] = ""
    if data.get("Value") is not None:
        import capo_quicksight.types.destination_parameter_value_configuration

        out["value"] = (
            capo_quicksight.types.destination_parameter_value_configuration._deserialize_json(
                data["Value"]
            )
        )
    else:
        raise DeserializationError("SetParameterValueConfiguration.value required")
    return out


def _redact_sensitive(value: SetParameterValueConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        import capo_quicksight.types.destination_parameter_value_configuration

        out["value"] = (
            capo_quicksight.types.destination_parameter_value_configuration._redact_sensitive(
                value["value"]
            )
        )
    return out
