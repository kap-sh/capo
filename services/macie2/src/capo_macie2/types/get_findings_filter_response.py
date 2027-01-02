"""Generated from Smithy shape ``com.amazonaws.macie2#GetFindingsFilterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__integer
    import capo_macie2.types.__string
    import capo_macie2.types.finding_criteria
    import capo_macie2.types.findings_filter_action
    import capo_macie2.types.tag_map


class GetFindingsFilterResponse(TypedDict, closed=True):
    action: NotRequired["capo_macie2.types.findings_filter_action.FindingsFilterAction"]
    """<p>The action that's performed on findings that match the filter criteria (findingCriteria). Possible values are: ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings.</p>"""
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the filter.</p>"""
    description: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom description of the filter.</p>"""
    finding_criteria: NotRequired["capo_macie2.types.finding_criteria.FindingCriteria"]
    """<p>The criteria that's used to filter findings.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the filter.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom name of the filter.</p>"""
    position: NotRequired["capo_macie2.types.__integer.__integer"]
    """<p>The position of the filter in the list of saved filters on the Amazon Macie console. This value also determines the order in which the filter is applied to findings, relative to other filters that are also applied to the findings.</p>"""
    tags: NotRequired["capo_macie2.types.tag_map.TagMap"]
    """<p>A map of key-value pairs that specifies which tags (keys and values) are associated with the filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingsFilterResponse:
    out: GetFindingsFilterResponse = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_macie2.types.findings_filter_action

        out["action"] = capo_macie2.types.findings_filter_action._deserialize_json(
            data["action"]
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("findingCriteria") is not None:
        import capo_macie2.types.finding_criteria

        out["finding_criteria"] = capo_macie2.types.finding_criteria._deserialize_json(
            data["findingCriteria"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("position") is not None:
        out["position"] = data["position"]
    if data.get("tags") is not None:
        import capo_macie2.types.tag_map

        out["tags"] = capo_macie2.types.tag_map._deserialize_json(data["tags"])
    return out
