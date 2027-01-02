"""Generated from Smithy shape ``com.amazonaws.macie2#GetCustomDataIdentifierResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__integer
    import capo_macie2.types.__list_of__string
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.severity_level_list
    import capo_macie2.types.tag_map


class GetCustomDataIdentifierResponse(TypedDict, closed=True):
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the custom data identifier.</p>"""
    created_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created.</p>"""
    deleted: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the custom data identifier was deleted. If you delete a custom data identifier, Amazon Macie doesn't delete it permanently. Instead, it soft deletes the identifier.</p>"""
    description: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom description of the custom data identifier.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the custom data identifier.</p>"""
    ignore_words: NotRequired["capo_macie2.types.__list_of__string.__listOf__string"]
    """<p>An array that lists specific character sequences (<i>ignore words</i>) to exclude from the results. If the text matched by the regular expression contains any string in this array, Amazon Macie ignores it. Ignore words are case sensitive.</p>"""
    keywords: NotRequired["capo_macie2.types.__list_of__string.__listOf__string"]
    """<p>An array that lists specific character sequences (<i>keywords</i>), one of which must precede and be within proximity (maximumMatchDistance) of the regular expression to match. Keywords aren't case sensitive.</p>"""
    maximum_match_distance: NotRequired["capo_macie2.types.__integer.__integer"]
    """<p>The maximum number of characters that can exist between the end of at least one complete character sequence specified by the keywords array and the end of the text that matches the regex pattern. If a complete keyword precedes all the text that matches the pattern and the keyword is within the specified distance, Amazon Macie includes the result. Otherwise, Macie excludes the result.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom name of the custom data identifier.</p>"""
    regex: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The regular expression (<i>regex</i>) that defines the pattern to match.</p>"""
    severity_levels: NotRequired[
        "capo_macie2.types.severity_level_list.SeverityLevelList"
    ]
    """<p>Specifies the severity that's assigned to findings that the custom data identifier produces, based on the number of occurrences of text that match the custom data identifier's detection criteria. By default, Amazon Macie creates findings for S3 objects that contain at least one occurrence of text that matches the detection criteria, and Macie assigns the MEDIUM severity to those findings.</p>"""
    tags: NotRequired["capo_macie2.types.tag_map.TagMap"]
    """<p>A map of key-value pairs that identifies the tags (keys and values) that are associated with the custom data identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCustomDataIdentifierResponse:
    out: GetCustomDataIdentifierResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["created_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("deleted") is not None:
        out["deleted"] = data["deleted"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("ignoreWords") is not None:
        import capo_macie2.types.__list_of__string

        out["ignore_words"] = capo_macie2.types.__list_of__string._deserialize_json(
            data["ignoreWords"]
        )
    if data.get("keywords") is not None:
        import capo_macie2.types.__list_of__string

        out["keywords"] = capo_macie2.types.__list_of__string._deserialize_json(
            data["keywords"]
        )
    if data.get("maximumMatchDistance") is not None:
        out["maximum_match_distance"] = data["maximumMatchDistance"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("regex") is not None:
        out["regex"] = data["regex"]
    if data.get("severityLevels") is not None:
        import capo_macie2.types.severity_level_list

        out["severity_levels"] = (
            capo_macie2.types.severity_level_list._deserialize_json(
                data["severityLevels"]
            )
        )
    if data.get("tags") is not None:
        import capo_macie2.types.tag_map

        out["tags"] = capo_macie2.types.tag_map._deserialize_json(data["tags"])
    return out
