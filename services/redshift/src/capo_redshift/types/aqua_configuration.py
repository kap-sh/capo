"""Generated from Smithy shape ``com.amazonaws.redshift#AquaConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.aqua_configuration_status
    import capo_redshift.types.aqua_status


class AquaConfiguration(TypedDict, closed=True):
    aqua_status: NotRequired["capo_redshift.types.aqua_status.AquaStatus"]
    """<p>This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).</p>"""
    aqua_configuration_status: NotRequired[
        "capo_redshift.types.aqua_configuration_status.AquaConfigurationStatus"
    ]
    """<p>This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AquaConfiguration:
    out: AquaConfiguration = {}  # type: ignore[typeddict-item]
    child_aqua_status = el.find("AquaStatus")
    if child_aqua_status is not None:
        import capo_redshift.types.aqua_status

        out["aqua_status"] = capo_redshift.types.aqua_status._deserialize_query(
            child_aqua_status
        )
    child_aqua_configuration_status = el.find("AquaConfigurationStatus")
    if child_aqua_configuration_status is not None:
        import capo_redshift.types.aqua_configuration_status

        out["aqua_configuration_status"] = (
            capo_redshift.types.aqua_configuration_status._deserialize_query(
                child_aqua_configuration_status
            )
        )
    return out
