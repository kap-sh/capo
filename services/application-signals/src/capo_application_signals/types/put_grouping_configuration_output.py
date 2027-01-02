"""Generated from Smithy shape ``com.amazonaws.applicationsignals#PutGroupingConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_application_signals.errors import DeserializationError

if TYPE_CHECKING:
    import capo_application_signals.types.grouping_configuration


class PutGroupingConfigurationOutput(TypedDict, closed=True):
    grouping_configuration: (
        "capo_application_signals.types.grouping_configuration.GroupingConfiguration"
    )
    """<p>A structure containing the updated grouping configuration, including all grouping attribute definitions and the timestamp when it was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutGroupingConfigurationOutput:
    out: PutGroupingConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("GroupingConfiguration") is not None:
        import capo_application_signals.types.grouping_configuration

        out["grouping_configuration"] = (
            capo_application_signals.types.grouping_configuration._deserialize_json(
                data["GroupingConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutGroupingConfigurationOutput.grouping_configuration required"
        )
    return out
