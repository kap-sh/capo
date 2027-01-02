"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupConfigurationParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_configuration_parameter_name
    import capo_resource_groups.types.group_configuration_parameter_value_list


class GroupConfigurationParameter(TypedDict, closed=True):
    name: "capo_resource_groups.types.group_configuration_parameter_name.GroupConfigurationParameterName"
    """<p>The name of the group configuration parameter. For the list of parameters that you can use with each configuration item type, see <a href="https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html#about-slg-types">Supported resource types and parameters</a>.</p>"""
    values: NotRequired[
        "capo_resource_groups.types.group_configuration_parameter_value_list.GroupConfigurationParameterValueList"
    ]
    """<p>The value or values to be used for the specified parameter. For the list of values you can use with each parameter, see <a href="https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html#about-slg-types">Supported resource types and parameters</a>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GroupConfigurationParameter) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "values" in value:
        import capo_resource_groups.types.group_configuration_parameter_value_list

        out["Values"] = (
            capo_resource_groups.types.group_configuration_parameter_value_list._serialize_json(
                value["values"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GroupConfigurationParameter:
    out: GroupConfigurationParameter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Values") is not None:
        import capo_resource_groups.types.group_configuration_parameter_value_list

        out["values"] = (
            capo_resource_groups.types.group_configuration_parameter_value_list._deserialize_json(
                data["Values"]
            )
        )
    return out
