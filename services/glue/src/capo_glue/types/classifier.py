"""Generated from Smithy shape ``com.amazonaws.glue#Classifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.csv_classifier
    import capo_glue.types.grok_classifier
    import capo_glue.types.json_classifier
    import capo_glue.types.xml_classifier


class Classifier(TypedDict, closed=True):
    grok_classifier: NotRequired["capo_glue.types.grok_classifier.GrokClassifier"]
    """<p>A classifier that uses <code>grok</code>.</p>"""
    xml_classifier: NotRequired["capo_glue.types.xml_classifier.XMLClassifier"]
    """<p>A classifier for XML content.</p>"""
    json_classifier: NotRequired["capo_glue.types.json_classifier.JsonClassifier"]
    """<p>A classifier for JSON content.</p>"""
    csv_classifier: NotRequired["capo_glue.types.csv_classifier.CsvClassifier"]
    """<p>A classifier for comma-separated values (CSV).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Classifier:
    out: Classifier = {}  # type: ignore[typeddict-item]
    if data.get("GrokClassifier") is not None:
        import capo_glue.types.grok_classifier

        out["grok_classifier"] = (
            capo_glue.types.grok_classifier._deserialize_aws_json_1_1(
                data["GrokClassifier"]
            )
        )
    if data.get("XMLClassifier") is not None:
        import capo_glue.types.xml_classifier

        out["xml_classifier"] = (
            capo_glue.types.xml_classifier._deserialize_aws_json_1_1(
                data["XMLClassifier"]
            )
        )
    if data.get("JsonClassifier") is not None:
        import capo_glue.types.json_classifier

        out["json_classifier"] = (
            capo_glue.types.json_classifier._deserialize_aws_json_1_1(
                data["JsonClassifier"]
            )
        )
    if data.get("CsvClassifier") is not None:
        import capo_glue.types.csv_classifier

        out["csv_classifier"] = (
            capo_glue.types.csv_classifier._deserialize_aws_json_1_1(
                data["CsvClassifier"]
            )
        )
    return out
