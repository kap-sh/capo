"""Generated from Smithy shape ``com.amazonaws.inspector#ExclusionPreview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.attribute_list
    import capo_inspector.types.scope_list
    import capo_inspector.types.text


class ExclusionPreview(TypedDict, closed=True):
    title: "capo_inspector.types.text.Text"
    """<p>The name of the exclusion preview.</p>"""
    description: "capo_inspector.types.text.Text"
    """<p>The description of the exclusion preview.</p>"""
    recommendation: "capo_inspector.types.text.Text"
    """<p>The recommendation for the exclusion preview.</p>"""
    scopes: "capo_inspector.types.scope_list.ScopeList"
    """<p>The AWS resources for which the exclusion preview pertains.</p>"""
    attributes: NotRequired["capo_inspector.types.attribute_list.AttributeList"]
    """<p>The system-defined attributes for the exclusion preview.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExclusionPreview:
    out: ExclusionPreview = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("recommendation") is not None:
        out["recommendation"] = data["recommendation"]
    else:
        out["recommendation"] = ""
    if data.get("scopes") is not None:
        import capo_inspector.types.scope_list

        out["scopes"] = capo_inspector.types.scope_list._deserialize_aws_json_1_1(
            data["scopes"]
        )
    else:
        out["scopes"] = []
    if data.get("attributes") is not None:
        import capo_inspector.types.attribute_list

        out["attributes"] = (
            capo_inspector.types.attribute_list._deserialize_aws_json_1_1(
                data["attributes"]
            )
        )
    return out
