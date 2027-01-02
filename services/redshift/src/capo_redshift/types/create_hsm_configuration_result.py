"""Generated from Smithy shape ``com.amazonaws.redshift#CreateHsmConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.hsm_configuration


class CreateHsmConfigurationResult(TypedDict, closed=True):
    hsm_configuration: NotRequired[
        "capo_redshift.types.hsm_configuration.HsmConfiguration"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateHsmConfigurationResult:
    out: CreateHsmConfigurationResult = {}  # type: ignore[typeddict-item]
    child_hsm_configuration = el.find("HsmConfiguration")
    if child_hsm_configuration is not None:
        import capo_redshift.types.hsm_configuration

        out["hsm_configuration"] = (
            capo_redshift.types.hsm_configuration._deserialize_query(
                child_hsm_configuration
            )
        )
    return out
