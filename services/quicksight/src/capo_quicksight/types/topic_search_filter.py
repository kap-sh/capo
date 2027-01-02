"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicSearchFilter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.sensitive_string
    import capo_quicksight.types.topic_filter_attribute
    import capo_quicksight.types.topic_filter_operator


class TopicSearchFilter(TypedDict, closed=True):
    operator: "capo_quicksight.types.topic_filter_operator.TopicFilterOperator"
    """<p>The operator like equals or like.</p>"""
    name: "capo_quicksight.types.topic_filter_attribute.TopicFilterAttribute"
    """<p>The name of the topic search filter.</p>"""
    value: "capo_quicksight.types.sensitive_string.SensitiveString"
    """<p>The value of the topic search filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicSearchFilter) -> dict:
    out: dict = {}
    import capo_quicksight.types.topic_filter_operator

    out["Operator"] = capo_quicksight.types.topic_filter_operator._serialize_json(
        value["operator"]
    )
    import capo_quicksight.types.topic_filter_attribute

    out["Name"] = capo_quicksight.types.topic_filter_attribute._serialize_json(
        value["name"]
    )
    out["Value"] = value["value"]
    return out


def _redact_sensitive(value: TopicSearchFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
