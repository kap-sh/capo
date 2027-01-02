"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ListConfigurationManagersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_manager_list


class ListConfigurationManagersOutput(TypedDict, closed=True):
    configuration_managers_list: NotRequired[
        "capo_ssm_quicksetup.types.configuration_manager_list.ConfigurationManagerList"
    ]
    """<p>The configuration managers returned by the request.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to use when requesting the next set of configuration managers. If there are no additional operations to return, the string is empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationManagersOutput:
    out: ListConfigurationManagersOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationManagersList") is not None:
        import capo_ssm_quicksetup.types.configuration_manager_list

        out["configuration_managers_list"] = (
            capo_ssm_quicksetup.types.configuration_manager_list._deserialize_json(
                data["ConfigurationManagersList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
