"""Generated from Smithy shape ``com.amazonaws.continuum#FindingPosture``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.finding_category
    import capo_continuum.types.finding_compliance_check_list
    import capo_continuum.types.finding_description
    import capo_continuum.types.finding_string_list


class FindingPosture(TypedDict, closed=True):
    application: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The application.</p>"""
    application_uid: NotRequired[
        "capo_continuum.types.finding_category.FindingCategory"
    ]
    """<p>The identifier of the application Uid.</p>"""
    application_version: NotRequired[
        "capo_continuum.types.finding_category.FindingCategory"
    ]
    """<p>The application Version.</p>"""
    control: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The control.</p>"""
    description: NotRequired[
        "capo_continuum.types.finding_description.FindingDescription"
    ]
    """<p>The description.</p>"""
    standards: NotRequired["capo_continuum.types.finding_string_list.FindingStringList"]
    """<p>The standards.</p>"""
    requirements: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The requirements.</p>"""
    checks: NotRequired[
        "capo_continuum.types.finding_compliance_check_list.FindingComplianceCheckList"
    ]
    """<p>The checks.</p>"""
    status: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The current status of the resource.</p>"""
    status_id: NotRequired["int"]
    """<p>The identifier of the status.</p>"""
    remediation: NotRequired[
        "capo_continuum.types.finding_description.FindingDescription"
    ]
    """<p>The remediation.</p>"""
    remediation_references: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The remediation References.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingPosture:
    out: FindingPosture = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        out["application"] = data["application"]
    if data.get("applicationUid") is not None:
        out["application_uid"] = data["applicationUid"]
    if data.get("applicationVersion") is not None:
        out["application_version"] = data["applicationVersion"]
    if data.get("control") is not None:
        out["control"] = data["control"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("standards") is not None:
        import capo_continuum.types.finding_string_list

        out["standards"] = capo_continuum.types.finding_string_list._deserialize_json(
            data["standards"]
        )
    if data.get("requirements") is not None:
        import capo_continuum.types.finding_string_list

        out["requirements"] = (
            capo_continuum.types.finding_string_list._deserialize_json(
                data["requirements"]
            )
        )
    if data.get("checks") is not None:
        import capo_continuum.types.finding_compliance_check_list

        out["checks"] = (
            capo_continuum.types.finding_compliance_check_list._deserialize_json(
                data["checks"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusId") is not None:
        out["status_id"] = data["statusId"]
    if data.get("remediation") is not None:
        out["remediation"] = data["remediation"]
    if data.get("remediationReferences") is not None:
        import capo_continuum.types.finding_string_list

        out["remediation_references"] = (
            capo_continuum.types.finding_string_list._deserialize_json(
                data["remediationReferences"]
            )
        )
    return out
