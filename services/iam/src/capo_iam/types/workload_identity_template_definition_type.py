"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityTemplateDefinitionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.map_string_workload_identity_replacement_value_entry


class WorkloadIdentityTemplateDefinitionType(TypedDict, closed=True):
    template_definition_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the service-owned template definition to render from.</p>"""
    replacement_values: NotRequired[
        "capo_iam.types.map_string_workload_identity_replacement_value_entry.mapStringWorkloadIdentityReplacementValueEntry"
    ]
    """<p>The values the definition leaves open, keyed by the name the definition gives each one.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityTemplateDefinitionType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}TemplateDefinitionArn", str(value["template_definition_arn"]))
    )
    if "replacement_values" in value:
        import capo_iam.types.map_string_workload_identity_replacement_value_entry

        capo_iam.types.map_string_workload_identity_replacement_value_entry.serialize_query(
            value["replacement_values"], pairs, f"{key_prefix}ReplacementValues"
        )


def deserialize_query(el: Element) -> WorkloadIdentityTemplateDefinitionType:
    out: WorkloadIdentityTemplateDefinitionType = {}  # type: ignore[typeddict-item]
    child_template_definition_arn = el.find("TemplateDefinitionArn")
    if child_template_definition_arn is not None:
        out["template_definition_arn"] = str(child_template_definition_arn.text or "")
    else:
        out["template_definition_arn"] = ""
    child_replacement_values = el.find("ReplacementValues")
    if child_replacement_values is not None:
        import capo_iam.types.map_string_workload_identity_replacement_value_entry

        out["replacement_values"] = (
            capo_iam.types.map_string_workload_identity_replacement_value_entry.deserialize_query(
                child_replacement_values
            )
        )
    return out
