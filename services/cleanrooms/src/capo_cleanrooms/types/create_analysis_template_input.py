"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CreateAnalysisTemplateInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_format
    import capo_cleanrooms.types.analysis_parameter_list
    import capo_cleanrooms.types.analysis_schema
    import capo_cleanrooms.types.analysis_source
    import capo_cleanrooms.types.error_message_configuration
    import capo_cleanrooms.types.membership_identifier
    import capo_cleanrooms.types.resource_description
    import capo_cleanrooms.types.synthetic_data_parameters
    import capo_cleanrooms.types.table_alias
    import capo_cleanrooms.types.tag_map


class CreateAnalysisTemplateInput(TypedDict, closed=True):
    description: NotRequired[
        "capo_cleanrooms.types.resource_description.ResourceDescription"
    ]
    """<p>The description of the analysis template.</p>"""
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>The identifier for a membership resource.</p>"""
    name: "capo_cleanrooms.types.table_alias.TableAlias"
    """<p>The name of the analysis template.</p>"""
    format: "capo_cleanrooms.types.analysis_format.AnalysisFormat"
    """<p>The format of the analysis template.</p>"""
    source: "capo_cleanrooms.types.analysis_source.AnalysisSource"
    """<p>The information in the analysis template.</p>"""
    tags: NotRequired["capo_cleanrooms.types.tag_map.TagMap"]
    """<p>An optional label that you can assign to a resource when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to this resource.</p>"""
    analysis_parameters: NotRequired[
        "capo_cleanrooms.types.analysis_parameter_list.AnalysisParameterList"
    ]
    """<p>The parameters of the analysis template.</p>"""
    schema: NotRequired["capo_cleanrooms.types.analysis_schema.AnalysisSchema"]
    error_message_configuration: NotRequired[
        "capo_cleanrooms.types.error_message_configuration.ErrorMessageConfiguration"
    ]
    """<p>The configuration that specifies the level of detail in error messages returned by analyses using this template. When set to <code>DETAILED</code>, error messages include more information to help troubleshoot issues with PySpark jobs. Detailed error messages may expose underlying data, including sensitive information. Recommended for faster troubleshooting in development and testing environments.</p>"""
    synthetic_data_parameters: NotRequired[
        "capo_cleanrooms.types.synthetic_data_parameters.SyntheticDataParameters"
    ]
    """<p>The parameters for generating synthetic data when running the analysis template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAnalysisTemplateInput) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    out["name"] = value["name"]
    import capo_cleanrooms.types.analysis_format

    out["format"] = capo_cleanrooms.types.analysis_format._serialize_json(
        value["format"]
    )
    import capo_cleanrooms.types.analysis_source

    out["source"] = capo_cleanrooms.types.analysis_source._serialize_json(
        value["source"]
    )
    if "tags" in value:
        import capo_cleanrooms.types.tag_map

        out["tags"] = capo_cleanrooms.types.tag_map._serialize_json(value["tags"])
    if "analysis_parameters" in value:
        import capo_cleanrooms.types.analysis_parameter_list

        out["analysisParameters"] = (
            capo_cleanrooms.types.analysis_parameter_list._serialize_json(
                value["analysis_parameters"]
            )
        )
    if "schema" in value:
        import capo_cleanrooms.types.analysis_schema

        out["schema"] = capo_cleanrooms.types.analysis_schema._serialize_json(
            value["schema"]
        )
    if "error_message_configuration" in value:
        import capo_cleanrooms.types.error_message_configuration

        out["errorMessageConfiguration"] = (
            capo_cleanrooms.types.error_message_configuration._serialize_json(
                value["error_message_configuration"]
            )
        )
    if "synthetic_data_parameters" in value:
        import capo_cleanrooms.types.synthetic_data_parameters

        out["syntheticDataParameters"] = (
            capo_cleanrooms.types.synthetic_data_parameters._serialize_json(
                value["synthetic_data_parameters"]
            )
        )
    return out


def _redact_sensitive(value: CreateAnalysisTemplateInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source" in value:
        import capo_cleanrooms.types.analysis_source

        out["source"] = capo_cleanrooms.types.analysis_source._redact_sensitive(
            value["source"]
        )
    if "analysis_parameters" in value:
        import capo_cleanrooms.types.analysis_parameter_list

        out["analysis_parameters"] = (
            capo_cleanrooms.types.analysis_parameter_list._redact_sensitive(
                value["analysis_parameters"]
            )
        )
    return out
