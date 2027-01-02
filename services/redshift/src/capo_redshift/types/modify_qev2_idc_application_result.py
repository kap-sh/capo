"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyQev2IdcApplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.qev2_idc_application


class ModifyQev2IdcApplicationResult(TypedDict, closed=True):
    qev2_idc_application: NotRequired[
        "capo_redshift.types.qev2_idc_application.Qev2IdcApplication"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyQev2IdcApplicationResult:
    out: ModifyQev2IdcApplicationResult = {}  # type: ignore[typeddict-item]
    child_qev2_idc_application = el.find("Qev2IdcApplication")
    if child_qev2_idc_application is not None:
        import capo_redshift.types.qev2_idc_application

        out["qev2_idc_application"] = (
            capo_redshift.types.qev2_idc_application._deserialize_query(
                child_qev2_idc_application
            )
        )
    return out
