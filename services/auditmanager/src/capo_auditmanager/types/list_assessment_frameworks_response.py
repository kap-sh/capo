"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListAssessmentFrameworksResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.framework_metadata_list
    import capo_auditmanager.types.token


class ListAssessmentFrameworksResponse(TypedDict, closed=True):
    framework_metadata_list: NotRequired[
        "capo_auditmanager.types.framework_metadata_list.FrameworkMetadataList"
    ]
    """<p> A list of metadata that the <code>ListAssessmentFrameworks</code> API returns for each framework.</p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p> The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssessmentFrameworksResponse:
    out: ListAssessmentFrameworksResponse = {}  # type: ignore[typeddict-item]
    if data.get("frameworkMetadataList") is not None:
        import capo_auditmanager.types.framework_metadata_list

        out["framework_metadata_list"] = (
            capo_auditmanager.types.framework_metadata_list._deserialize_json(
                data["frameworkMetadataList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListAssessmentFrameworksResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "framework_metadata_list" in value:
        import capo_auditmanager.types.framework_metadata_list

        out["framework_metadata_list"] = (
            capo_auditmanager.types.framework_metadata_list._redact_sensitive(
                value["framework_metadata_list"]
            )
        )
    return out
