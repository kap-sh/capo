"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListTestTemplateVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.test_template_version_summary_list


class ListTestTemplateVersionsResponse(TypedDict, closed=True):
    test_template_versions: "capo_resiliencehubv2.types.test_template_version_summary_list.TestTemplateVersionSummaryList"
    """<p>The versions of the test template.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTestTemplateVersionsResponse) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.test_template_version_summary_list

    out["testTemplateVersions"] = (
        capo_resiliencehubv2.types.test_template_version_summary_list.serialize_json(
            value["test_template_versions"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListTestTemplateVersionsResponse:
    out: ListTestTemplateVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateVersions") is not None:
        import capo_resiliencehubv2.types.test_template_version_summary_list

        out["test_template_versions"] = (
            capo_resiliencehubv2.types.test_template_version_summary_list.deserialize_json(
                data["testTemplateVersions"]
            )
        )
    else:
        out["test_template_versions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
