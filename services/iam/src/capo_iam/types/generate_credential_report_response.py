"""Generated from Smithy shape ``com.amazonaws.iam#GenerateCredentialReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.report_state_description_type
    import capo_iam.types.report_state_type


class GenerateCredentialReportResponse(TypedDict, closed=True):
    state: NotRequired["capo_iam.types.report_state_type.ReportStateType"]
    """<p>Information about the state of the credential report.</p>"""
    description: NotRequired[
        "capo_iam.types.report_state_description_type.ReportStateDescriptionType"
    ]
    """<p>Information about the credential report.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GenerateCredentialReportResponse:
    out: GenerateCredentialReportResponse = {}  # type: ignore[typeddict-item]
    child_state = el.find("State")
    if child_state is not None:
        import capo_iam.types.report_state_type

        out["state"] = capo_iam.types.report_state_type._deserialize_query(child_state)
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    return out
