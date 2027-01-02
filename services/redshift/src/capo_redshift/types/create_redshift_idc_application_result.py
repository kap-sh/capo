"""Generated from Smithy shape ``com.amazonaws.redshift#CreateRedshiftIdcApplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.redshift_idc_application


class CreateRedshiftIdcApplicationResult(TypedDict, closed=True):
    redshift_idc_application: NotRequired[
        "capo_redshift.types.redshift_idc_application.RedshiftIdcApplication"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateRedshiftIdcApplicationResult:
    out: CreateRedshiftIdcApplicationResult = {}  # type: ignore[typeddict-item]
    child_redshift_idc_application = el.find("RedshiftIdcApplication")
    if child_redshift_idc_application is not None:
        import capo_redshift.types.redshift_idc_application

        out["redshift_idc_application"] = (
            capo_redshift.types.redshift_idc_application._deserialize_query(
                child_redshift_idc_application
            )
        )
    return out
